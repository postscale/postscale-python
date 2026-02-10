from __future__ import annotations

import logging
import time
from typing import Any, Dict, Optional, Union

import httpx

from .errors import (
    APIError,
    AuthenticationError,
    InternalServerError,
    NotFoundError,
    RateLimitError,
    ValidationError,
)
from .types import APIResponse, PaginatedResponse

logger = logging.getLogger("postscale")

DEFAULT_BASE_URL = "https://api.postscale.io"
DEFAULT_TIMEOUT = 30.0  # seconds
DEFAULT_RETRIES = 3


class HTTPClient:
    """Low-level HTTP client wrapper around httpx.

    Handles authentication, retries with exponential backoff, error mapping,
    and debug logging. Used internally by resource classes.
    """

    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: Union[int, float] = DEFAULT_TIMEOUT,
        retries: int = DEFAULT_RETRIES,
        debug: bool = False,
    ) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = float(timeout) if isinstance(timeout, int) and timeout > 1000 else float(timeout)
        # If timeout was given in milliseconds (e.g. 30000), convert to seconds
        if self.timeout > 1000:
            self.timeout = self.timeout / 1000.0
        self.retries = retries
        self.debug = debug

        if debug:
            logging.basicConfig()
            logger.setLevel(logging.DEBUG)

        self._sync_client: Optional[httpx.Client] = None
        self._async_client: Optional[httpx.AsyncClient] = None

    def _get_headers(self) -> Dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "postscale-python/0.1.0",
        }

    @property
    def sync_client(self) -> httpx.Client:
        if self._sync_client is None or self._sync_client.is_closed:
            self._sync_client = httpx.Client(
                base_url=self.base_url,
                headers=self._get_headers(),
                timeout=httpx.Timeout(self.timeout),
            )
        return self._sync_client

    @property
    def async_client(self) -> httpx.AsyncClient:
        if self._async_client is None or self._async_client.is_closed:
            self._async_client = httpx.AsyncClient(
                base_url=self.base_url,
                headers=self._get_headers(),
                timeout=httpx.Timeout(self.timeout),
            )
        return self._async_client

    def close(self) -> None:
        """Close the underlying sync HTTP client."""
        if self._sync_client is not None and not self._sync_client.is_closed:
            self._sync_client.close()
            self._sync_client = None

    async def aclose(self) -> None:
        """Close the underlying async HTTP client."""
        if self._async_client is not None and not self._async_client.is_closed:
            await self._async_client.close()
            self._async_client = None

    def _should_retry(self, status_code: int) -> bool:
        return status_code == 429 or status_code >= 500

    def _get_retry_delay(self, attempt: int, response: Optional[httpx.Response] = None) -> float:
        """Calculate retry delay with exponential backoff.

        For 429 responses, uses ``retry_after_seconds`` from the response body if available.
        Otherwise falls back to exponential backoff: 0.5s, 1s, 2s, ...
        """
        if response is not None and response.status_code == 429:
            try:
                body = response.json()
                retry_after = body.get("retry_after_seconds")
                if retry_after is not None:
                    return min(float(retry_after), 60.0)
            except Exception:
                pass
        return min(0.5 * (2 ** attempt), 30.0)

    def _handle_error_response(self, response: httpx.Response) -> None:
        """Parse an error response and raise the appropriate exception."""
        status_code = response.status_code
        body: Dict[str, Any] = {}
        message = f"HTTP {status_code}"

        try:
            body = response.json()
        except Exception:
            message = response.text or message

        # Standard error format: { "success": false, "error": { "code": "...", "message": "..." } }
        error_obj = body.get("error", {})
        if isinstance(error_obj, dict):
            message = error_obj.get("message", message)
            code = error_obj.get("code", "")
        elif isinstance(error_obj, str):
            # Rate limit format: { "error": "rate_limit_exceeded", "message": "..." }
            code = error_obj
            message = body.get("message", message)
        else:
            code = ""

        if status_code == 401:
            raise AuthenticationError(message=message, body=body)

        if status_code == 429:
            raise RateLimitError(
                message=message,
                limit_type=body.get("limit_type"),
                limit=body.get("limit"),
                used=body.get("used"),
                retry_after_seconds=body.get("retry_after_seconds"),
                warming_phase=body.get("warming_phase"),
                body=body,
            )

        if status_code == 404:
            raise NotFoundError(message=message, body=body)

        if status_code in (400, 422):
            raise ValidationError(message=message, status_code=status_code, body=body)

        if status_code >= 500:
            raise InternalServerError(message=message, status_code=status_code, body=body)

        raise APIError(message=message, status_code=status_code, code=code, body=body)

    def request(
        self,
        method: str,
        path: str,
        *,
        json: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
        paginated: bool = False,
    ) -> APIResponse:
        """Make a synchronous HTTP request with retries.

        Args:
            method: HTTP method (GET, POST, PUT, PATCH, DELETE).
            path: API path (e.g., ``/v1/emails/send``).
            json: JSON request body.
            params: Query parameters. ``None`` values are stripped.
            paginated: If True, return a ``PaginatedResponse``.

        Returns:
            An ``APIResponse`` or ``PaginatedResponse`` wrapping the JSON data.

        Raises:
            PostscaleError: On any API or network error.
        """
        # Strip None values from params
        if params:
            params = {k: v for k, v in params.items() if v is not None}
            if not params:
                params = None

        last_exception: Optional[Exception] = None

        for attempt in range(self.retries + 1):
            try:
                logger.debug(
                    "Request %s %s (attempt %d/%d)",
                    method,
                    path,
                    attempt + 1,
                    self.retries + 1,
                )
                if json is not None:
                    logger.debug("Request body: %s", json)

                response = self.sync_client.request(
                    method=method,
                    url=path,
                    json=json,
                    params=params,
                )

                logger.debug("Response %d: %s", response.status_code, response.text[:500])

                if response.status_code >= 400:
                    if self._should_retry(response.status_code) and attempt < self.retries:
                        delay = self._get_retry_delay(attempt, response)
                        logger.debug("Retrying after %.1fs due to %d", delay, response.status_code)
                        time.sleep(delay)
                        continue
                    self._handle_error_response(response)

                # 204 No Content
                if response.status_code == 204:
                    return APIResponse({})

                data = response.json()
                if paginated:
                    return PaginatedResponse(data)
                return APIResponse(data)

            except (
                httpx.ConnectError,
                httpx.ConnectTimeout,
                httpx.ReadTimeout,
                httpx.WriteTimeout,
                httpx.PoolTimeout,
            ) as exc:
                last_exception = exc
                if attempt < self.retries:
                    delay = self._get_retry_delay(attempt)
                    logger.debug("Retrying after %.1fs due to %s", delay, type(exc).__name__)
                    time.sleep(delay)
                    continue
                raise

        # Should not reach here, but just in case
        if last_exception is not None:
            raise last_exception
        raise RuntimeError("Unexpected retry loop exit")

    async def arequest(
        self,
        method: str,
        path: str,
        *,
        json: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
        paginated: bool = False,
    ) -> APIResponse:
        """Make an asynchronous HTTP request with retries.

        Same interface and behavior as ``request()``, but uses ``asyncio.sleep``
        for retry delays and the async httpx client.
        """
        import asyncio

        if params:
            params = {k: v for k, v in params.items() if v is not None}
            if not params:
                params = None

        last_exception: Optional[Exception] = None

        for attempt in range(self.retries + 1):
            try:
                logger.debug(
                    "Async request %s %s (attempt %d/%d)",
                    method,
                    path,
                    attempt + 1,
                    self.retries + 1,
                )
                if json is not None:
                    logger.debug("Request body: %s", json)

                response = await self.async_client.request(
                    method=method,
                    url=path,
                    json=json,
                    params=params,
                )

                logger.debug("Response %d: %s", response.status_code, response.text[:500])

                if response.status_code >= 400:
                    if self._should_retry(response.status_code) and attempt < self.retries:
                        delay = self._get_retry_delay(attempt, response)
                        logger.debug("Retrying after %.1fs due to %d", delay, response.status_code)
                        await asyncio.sleep(delay)
                        continue
                    self._handle_error_response(response)

                if response.status_code == 204:
                    return APIResponse({})

                data = response.json()
                if paginated:
                    return PaginatedResponse(data)
                return APIResponse(data)

            except (
                httpx.ConnectError,
                httpx.ConnectTimeout,
                httpx.ReadTimeout,
                httpx.WriteTimeout,
                httpx.PoolTimeout,
            ) as exc:
                last_exception = exc
                if attempt < self.retries:
                    delay = self._get_retry_delay(attempt)
                    logger.debug("Retrying after %.1fs due to %s", delay, type(exc).__name__)
                    await asyncio.sleep(delay)
                    continue
                raise

        if last_exception is not None:
            raise last_exception
        raise RuntimeError("Unexpected retry loop exit")

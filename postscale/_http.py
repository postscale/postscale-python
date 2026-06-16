from __future__ import annotations

import asyncio
import email.utils
import os
import time
from collections.abc import Mapping
from datetime import datetime, timezone
from typing import Any, Literal

import httpx

from .errors import PostscaleConfigurationError
from .types import PostscaleAPIError, PostscaleHeaders, PostscaleResult

DEFAULT_BASE_URL = "https://api.postscale.io"
DEFAULT_TIMEOUT = 30.0
DEFAULT_MAX_RETRIES = 3
SDK_VERSION = "1.0.0"

IDEMPOTENT_METHODS = {"GET", "HEAD", "OPTIONS"}
ParseAs = Literal["json", "text", "bytes", "void"]


class PostscaleHttpClient:
    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        headers: Mapping[str, str] | None = None,
        client: httpx.Client | None = None,
        async_client: httpx.AsyncClient | None = None,
    ) -> None:
        resolved_key = api_key or os.environ.get("POSTSCALE_API_KEY")
        if not resolved_key:
            raise PostscaleConfigurationError(
                "A Postscale API key is required. Pass api_key or set POSTSCALE_API_KEY."
            )

        self.api_key = resolved_key
        resolved_base_url = base_url or os.environ.get("POSTSCALE_BASE_URL") or DEFAULT_BASE_URL
        self.base_url = resolved_base_url.rstrip("/")
        self.timeout = timeout
        self.max_retries = max(0, max_retries)
        self.default_headers = dict(headers or {})
        self._client = client
        self._async_client = async_client
        self._owns_client = client is None
        self._owns_async_client = async_client is None

    def request(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        params: Mapping[str, Any] | None = None,
        parse_as: ParseAs = "json",
    ) -> PostscaleResult[Any]:
        method = method.upper()
        attempts = self._max_attempts(method)
        last_error: PostscaleAPIError | None = None

        for attempt in range(attempts):
            try:
                response = self.sync_client.request(
                    method,
                    self._url(path),
                    json=json,
                    params=_clean_params(params),
                    headers=self._headers(),
                )
            except httpx.HTTPError as exc:
                last_error = PostscaleAPIError(
                    message=str(exc),
                    code="application_error",
                    status_code=None,
                )
                if attempt + 1 < attempts:
                    time.sleep(_backoff(attempt))
                    continue
                return _failure(last_error)

            headers = _response_headers(response.headers)
            if response.is_success:
                return PostscaleResult(
                    data=_parse_success(response, parse_as),
                    error=None,
                    headers=headers,
                )

            body = _parse_error_body(response)
            error = _build_api_error(response.status_code, body, headers.request_id)
            last_error = error
            if _should_retry(method, response.status_code, attempt, attempts):
                time.sleep(_retry_delay(response.headers, body, attempt))
                continue
            return PostscaleResult(data=None, error=error, headers=headers)

        return _failure(
            last_error
            or PostscaleAPIError(
                message="Postscale API request failed after all retry attempts.",
                code="application_error",
                status_code=None,
            )
        )

    async def arequest(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        params: Mapping[str, Any] | None = None,
        parse_as: ParseAs = "json",
    ) -> PostscaleResult[Any]:
        method = method.upper()
        attempts = self._max_attempts(method)
        last_error: PostscaleAPIError | None = None

        for attempt in range(attempts):
            try:
                response = await self.async_client.request(
                    method,
                    self._url(path),
                    json=json,
                    params=_clean_params(params),
                    headers=self._headers(),
                )
            except httpx.HTTPError as exc:
                last_error = PostscaleAPIError(
                    message=str(exc),
                    code="application_error",
                    status_code=None,
                )
                if attempt + 1 < attempts:
                    await asyncio.sleep(_backoff(attempt))
                    continue
                return _failure(last_error)

            headers = _response_headers(response.headers)
            if response.is_success:
                return PostscaleResult(
                    data=_parse_success(response, parse_as),
                    error=None,
                    headers=headers,
                )

            body = _parse_error_body(response)
            error = _build_api_error(response.status_code, body, headers.request_id)
            last_error = error
            if _should_retry(method, response.status_code, attempt, attempts):
                await asyncio.sleep(_retry_delay(response.headers, body, attempt))
                continue
            return PostscaleResult(data=None, error=error, headers=headers)

        return _failure(
            last_error
            or PostscaleAPIError(
                message="Postscale API request failed after all retry attempts.",
                code="application_error",
                status_code=None,
            )
        )

    @property
    def sync_client(self) -> httpx.Client:
        if self._client is None or self._client.is_closed:
            self._client = httpx.Client(timeout=self.timeout)
            self._owns_client = True
        return self._client

    @property
    def async_client(self) -> httpx.AsyncClient:
        if self._async_client is None or self._async_client.is_closed:
            self._async_client = httpx.AsyncClient(timeout=self.timeout)
            self._owns_async_client = True
        return self._async_client

    def close(self) -> None:
        if self._owns_client and self._client is not None and not self._client.is_closed:
            self._client.close()

    async def aclose(self) -> None:
        if (
            self._owns_async_client
            and self._async_client is not None
            and not self._async_client.is_closed
        ):
            await self._async_client.aclose()

    def _headers(self) -> dict[str, str]:
        return {
            **self.default_headers,
            "Accept": "application/json",
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "User-Agent": f"postscale-python/{SDK_VERSION}",
        }

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def _max_attempts(self, method: str) -> int:
        if method not in IDEMPOTENT_METHODS:
            return 1
        return self.max_retries + 1


def _clean_params(params: Mapping[str, Any] | None) -> dict[str, Any] | None:
    if not params:
        return None
    cleaned = {key: value for key, value in params.items() if value is not None}
    return cleaned or None


def _response_headers(headers: httpx.Headers) -> PostscaleHeaders:
    return PostscaleHeaders(
        headers=headers,
        request_id=headers.get("X-Request-ID"),
        retry_after=headers.get("Retry-After"),
    )


def _parse_success(response: httpx.Response, parse_as: ParseAs) -> Any:
    if parse_as == "bytes":
        return response.content
    if parse_as == "text":
        return response.text
    if parse_as == "void" or response.status_code == 204:
        return None
    if not response.content:
        return None
    try:
        return response.json()
    except ValueError:
        return response.text


def _parse_error_body(response: httpx.Response) -> Any:
    if not response.content:
        return None
    try:
        return response.json()
    except ValueError:
        return response.text


def _build_api_error(status_code: int, body: Any, request_id: str | None) -> PostscaleAPIError:
    code, message = _parse_error_envelope(body)
    return PostscaleAPIError(
        message=message or f"Postscale API request failed with status {status_code}.",
        code=code or _default_error_code(status_code),
        status_code=status_code,
        request_id=request_id,
        body=body,
    )


def _parse_error_envelope(body: Any) -> tuple[str | None, str | None]:
    if isinstance(body, str):
        return None, body
    if not isinstance(body, dict):
        return None, None

    error = body.get("error")
    if isinstance(error, dict):
        code = error.get("code")
        message = error.get("message")
        return (
            code if isinstance(code, str) else None,
            message if isinstance(message, str) else None,
        )
    if isinstance(error, str):
        message = body.get("message")
        return error, message if isinstance(message, str) else error

    code = body.get("code")
    message = body.get("message")
    return (
        code if isinstance(code, str) else None,
        message if isinstance(message, str) else None,
    )


def _default_error_code(status_code: int) -> str:
    if status_code == 401:
        return "unauthorized"
    if status_code == 403:
        return "forbidden"
    if status_code == 404:
        return "not_found"
    if status_code == 409:
        return "conflict"
    if status_code == 422:
        return "unprocessable_entity"
    if status_code == 429:
        return "rate_limit_exceeded"
    if status_code >= 500:
        return "internal_error"
    return "api_error"


def _should_retry(method: str, status_code: int, attempt: int, attempts: int) -> bool:
    return (
        attempt + 1 < attempts
        and method in IDEMPOTENT_METHODS
        and (status_code == 429 or status_code >= 500)
    )


def _retry_delay(headers: httpx.Headers, body: Any, attempt: int) -> float:
    retry_after = headers.get("Retry-After")
    if retry_after:
        parsed = _parse_retry_after(retry_after)
        if parsed is not None:
            return parsed

    if isinstance(body, dict):
        seconds = body.get("retry_after_seconds")
        if isinstance(seconds, int | float) and seconds > 0:
            return float(seconds)

    return _backoff(attempt)


def _parse_retry_after(value: str) -> float | None:
    try:
        seconds = float(value)
    except ValueError:
        parsed = email.utils.parsedate_to_datetime(value)
        if parsed is None:
            return None
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return max(0.0, (parsed - datetime.now(timezone.utc)).total_seconds())
    return seconds if seconds > 0 else None


def _backoff(attempt: int) -> float:
    return float(min(0.25 * (2**attempt), 5.0))


def _failure(error: PostscaleAPIError) -> PostscaleResult[Any]:
    return PostscaleResult(
        data=None,
        error=error,
        headers=PostscaleHeaders(headers=httpx.Headers()),
    )

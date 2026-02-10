from __future__ import annotations

from typing import Any, Dict, Optional

from .._http import HTTPClient
from ..types import APIResponse, PaginatedResponse


class SuppressionsResource:
    """Synchronous resource for the Suppressions API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> PaginatedResponse:
        """List suppressed email addresses.

        Args:
            limit: Maximum number of results to return.
            offset: Number of results to skip.

        Returns:
            PaginatedResponse containing the suppression list.
        """
        params: Dict[str, Any] = {"limit": limit, "offset": offset}
        return self._http.request("GET", "/v1/suppressions", params=params, paginated=True)  # type: ignore[return-value]

    def check(self, email: str) -> APIResponse:
        """Check if an email address is suppressed.

        Args:
            email: The email address to check.

        Returns:
            APIResponse indicating whether the address is suppressed.
        """
        params: Dict[str, Any] = {"email": email}
        return self._http.request("GET", "/v1/suppressions/check", params=params)

    def add(self, email: str) -> APIResponse:
        """Add an email address to the suppression list.

        Args:
            email: The email address to suppress.

        Returns:
            APIResponse with the suppression details.
        """
        body: Dict[str, Any] = {"email": email}
        return self._http.request("POST", "/v1/suppressions", json=body)

    def remove(self, email: str) -> APIResponse:
        """Remove an email address from the suppression list.

        Args:
            email: The email address to unsuppress.

        Returns:
            APIResponse (empty on success).
        """
        return self._http.request("DELETE", f"/v1/suppressions/{email}")


class AsyncSuppressionsResource:
    """Asynchronous resource for the Suppressions API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> PaginatedResponse:
        """List suppressions (async). See ``SuppressionsResource.list()``."""
        params: Dict[str, Any] = {"limit": limit, "offset": offset}
        return await self._http.arequest("GET", "/v1/suppressions", params=params, paginated=True)  # type: ignore[return-value]

    async def check(self, email: str) -> APIResponse:
        """Check suppression (async). See ``SuppressionsResource.check()``."""
        params: Dict[str, Any] = {"email": email}
        return await self._http.arequest("GET", "/v1/suppressions/check", params=params)

    async def add(self, email: str) -> APIResponse:
        """Add suppression (async). See ``SuppressionsResource.add()``."""
        body: Dict[str, Any] = {"email": email}
        return await self._http.arequest("POST", "/v1/suppressions", json=body)

    async def remove(self, email: str) -> APIResponse:
        """Remove suppression (async). See ``SuppressionsResource.remove()``."""
        return await self._http.arequest("DELETE", f"/v1/suppressions/{email}")

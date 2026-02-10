from __future__ import annotations

from typing import Any, Dict, Optional

from .._http import HTTPClient
from ..types import APIResponse, PaginatedResponse


class InboundResource:
    """Synchronous resource for the Inbound API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        domain_id: Optional[str] = None,
        status: Optional[str] = None,
    ) -> PaginatedResponse:
        """List inbound emails.

        Args:
            limit: Maximum number of results to return.
            offset: Number of results to skip.
            domain_id: Filter by domain ID.
            status: Filter by status.

        Returns:
            PaginatedResponse containing the list of inbound emails.
        """
        params: Dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "domain_id": domain_id,
            "status": status,
        }
        return self._http.request("GET", "/v1/inbound", params=params, paginated=True)  # type: ignore[return-value]

    def get(self, inbound_id: str) -> APIResponse:
        """Get an inbound email by ID.

        Args:
            inbound_id: The inbound email identifier.

        Returns:
            APIResponse with the inbound email details.
        """
        return self._http.request("GET", f"/v1/inbound/{inbound_id}")

    def delete(self, inbound_id: str) -> APIResponse:
        """Delete an inbound email.

        Args:
            inbound_id: The inbound email identifier.

        Returns:
            APIResponse (empty on success).
        """
        return self._http.request("DELETE", f"/v1/inbound/{inbound_id}")


class AsyncInboundResource:
    """Asynchronous resource for the Inbound API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        domain_id: Optional[str] = None,
        status: Optional[str] = None,
    ) -> PaginatedResponse:
        """List inbound emails (async). See ``InboundResource.list()``."""
        params: Dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "domain_id": domain_id,
            "status": status,
        }
        return await self._http.arequest("GET", "/v1/inbound", params=params, paginated=True)  # type: ignore[return-value]

    async def get(self, inbound_id: str) -> APIResponse:
        """Get an inbound email by ID (async). See ``InboundResource.get()``."""
        return await self._http.arequest("GET", f"/v1/inbound/{inbound_id}")

    async def delete(self, inbound_id: str) -> APIResponse:
        """Delete an inbound email (async). See ``InboundResource.delete()``."""
        return await self._http.arequest("DELETE", f"/v1/inbound/{inbound_id}")

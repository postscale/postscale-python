from __future__ import annotations

from typing import Any, Dict, Optional

from .._http import HTTPClient
from ..types import APIResponse


class WarmingResource:
    """Synchronous resource for the Warming API.

    All warming endpoints are scoped to a specific domain:
    ``/v1/domains/{domain_id}/warming/...``
    """

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def status(self, domain_id: str) -> APIResponse:
        """Get the current warming status for a domain.

        Args:
            domain_id: The domain identifier.

        Returns:
            APIResponse with the warming status.
        """
        return self._http.request("GET", f"/v1/domains/{domain_id}/warming")

    def history(
        self,
        domain_id: str,
        *,
        limit: Optional[int] = None,
    ) -> APIResponse:
        """Get warming history for a domain.

        Args:
            domain_id: The domain identifier.
            limit: Maximum number of history entries to return.

        Returns:
            APIResponse with the warming history.
        """
        params: Dict[str, Any] = {"limit": limit}
        return self._http.request(
            "GET", f"/v1/domains/{domain_id}/warming/history", params=params
        )

    def start(
        self,
        domain_id: str,
        *,
        force: Optional[bool] = None,
    ) -> APIResponse:
        """Start the warming process for a domain.

        Args:
            domain_id: The domain identifier.
            force: Force start even if warming is already in progress.

        Returns:
            APIResponse with the warming status.
        """
        body: Dict[str, Any] = {}
        if force is not None:
            body["force"] = force
        return self._http.request(
            "POST", f"/v1/domains/{domain_id}/warming/start", json=body
        )

    def pause(
        self,
        domain_id: str,
        *,
        reason: Optional[str] = None,
    ) -> APIResponse:
        """Pause the warming process for a domain.

        Args:
            domain_id: The domain identifier.
            reason: Optional reason for pausing.

        Returns:
            APIResponse with the warming status.
        """
        body: Dict[str, Any] = {}
        if reason is not None:
            body["reason"] = reason
        return self._http.request(
            "POST", f"/v1/domains/{domain_id}/warming/pause", json=body
        )

    def resume(self, domain_id: str) -> APIResponse:
        """Resume the warming process for a domain.

        Args:
            domain_id: The domain identifier.

        Returns:
            APIResponse with the warming status.
        """
        return self._http.request("POST", f"/v1/domains/{domain_id}/warming/resume")


class AsyncWarmingResource:
    """Asynchronous resource for the Warming API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def status(self, domain_id: str) -> APIResponse:
        """Get warming status (async). See ``WarmingResource.status()``."""
        return await self._http.arequest("GET", f"/v1/domains/{domain_id}/warming")

    async def history(
        self,
        domain_id: str,
        *,
        limit: Optional[int] = None,
    ) -> APIResponse:
        """Get warming history (async). See ``WarmingResource.history()``."""
        params: Dict[str, Any] = {"limit": limit}
        return await self._http.arequest(
            "GET", f"/v1/domains/{domain_id}/warming/history", params=params
        )

    async def start(
        self,
        domain_id: str,
        *,
        force: Optional[bool] = None,
    ) -> APIResponse:
        """Start warming (async). See ``WarmingResource.start()``."""
        body: Dict[str, Any] = {}
        if force is not None:
            body["force"] = force
        return await self._http.arequest(
            "POST", f"/v1/domains/{domain_id}/warming/start", json=body
        )

    async def pause(
        self,
        domain_id: str,
        *,
        reason: Optional[str] = None,
    ) -> APIResponse:
        """Pause warming (async). See ``WarmingResource.pause()``."""
        body: Dict[str, Any] = {}
        if reason is not None:
            body["reason"] = reason
        return await self._http.arequest(
            "POST", f"/v1/domains/{domain_id}/warming/pause", json=body
        )

    async def resume(self, domain_id: str) -> APIResponse:
        """Resume warming (async). See ``WarmingResource.resume()``."""
        return await self._http.arequest("POST", f"/v1/domains/{domain_id}/warming/resume")

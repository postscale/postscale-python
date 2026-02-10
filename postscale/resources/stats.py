from __future__ import annotations

from typing import Any, Dict, Optional

from .._http import HTTPClient
from ..types import APIResponse


class StatsResource:
    """Synchronous resource for the Stats API.

    All stats endpoints are scoped to a specific domain:
    ``/v1/domains/{domain_id}/stats/...``
    """

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def aggregated(
        self,
        domain_id: str,
        *,
        days: Optional[int] = None,
    ) -> APIResponse:
        """Get aggregated stats for a domain.

        Args:
            domain_id: The domain identifier.
            days: Number of days to aggregate over.

        Returns:
            APIResponse with the aggregated statistics.
        """
        params: Dict[str, Any] = {"days": days}
        return self._http.request(
            "GET", f"/v1/domains/{domain_id}/stats", params=params
        )

    def daily(
        self,
        domain_id: str,
        *,
        days: Optional[int] = None,
    ) -> APIResponse:
        """Get daily stats for a domain.

        Args:
            domain_id: The domain identifier.
            days: Number of days of history to return.

        Returns:
            APIResponse with daily statistics.
        """
        params: Dict[str, Any] = {"days": days}
        return self._http.request(
            "GET", f"/v1/domains/{domain_id}/stats/daily", params=params
        )

    def hourly(
        self,
        domain_id: str,
        *,
        hours: Optional[int] = None,
    ) -> APIResponse:
        """Get hourly stats for a domain.

        Args:
            domain_id: The domain identifier.
            hours: Number of hours of history to return.

        Returns:
            APIResponse with hourly statistics.
        """
        params: Dict[str, Any] = {"hours": hours}
        return self._http.request(
            "GET", f"/v1/domains/{domain_id}/stats/hourly", params=params
        )

    def isp(
        self,
        domain_id: str,
        *,
        days: Optional[int] = None,
    ) -> APIResponse:
        """Get ISP-level stats for a domain.

        Args:
            domain_id: The domain identifier.
            days: Number of days of history to return.

        Returns:
            APIResponse with ISP-level statistics.
        """
        params: Dict[str, Any] = {"days": days}
        return self._http.request(
            "GET", f"/v1/domains/{domain_id}/stats/isp", params=params
        )


class AsyncStatsResource:
    """Asynchronous resource for the Stats API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def aggregated(
        self,
        domain_id: str,
        *,
        days: Optional[int] = None,
    ) -> APIResponse:
        """Get aggregated stats (async). See ``StatsResource.aggregated()``."""
        params: Dict[str, Any] = {"days": days}
        return await self._http.arequest(
            "GET", f"/v1/domains/{domain_id}/stats", params=params
        )

    async def daily(
        self,
        domain_id: str,
        *,
        days: Optional[int] = None,
    ) -> APIResponse:
        """Get daily stats (async). See ``StatsResource.daily()``."""
        params: Dict[str, Any] = {"days": days}
        return await self._http.arequest(
            "GET", f"/v1/domains/{domain_id}/stats/daily", params=params
        )

    async def hourly(
        self,
        domain_id: str,
        *,
        hours: Optional[int] = None,
    ) -> APIResponse:
        """Get hourly stats (async). See ``StatsResource.hourly()``."""
        params: Dict[str, Any] = {"hours": hours}
        return await self._http.arequest(
            "GET", f"/v1/domains/{domain_id}/stats/hourly", params=params
        )

    async def isp(
        self,
        domain_id: str,
        *,
        days: Optional[int] = None,
    ) -> APIResponse:
        """Get ISP stats (async). See ``StatsResource.isp()``."""
        params: Dict[str, Any] = {"days": days}
        return await self._http.arequest(
            "GET", f"/v1/domains/{domain_id}/stats/isp", params=params
        )

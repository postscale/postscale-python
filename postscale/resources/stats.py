from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types import PostscaleResult
from ._base import AsyncResource, SyncResource, encode_path


class StatsResource(SyncResource):
    def aggregate(
        self,
        domain_id: str,
        params: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return self._request(
            "GET",
            f"/v1/domains/{encode_path(domain_id)}/stats",
            params=params,
        )

    def daily(
        self,
        domain_id: str,
        params: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return self._request(
            "GET",
            f"/v1/domains/{encode_path(domain_id)}/stats/daily",
            params=params,
        )

    def hourly(
        self,
        domain_id: str,
        params: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return self._request(
            "GET",
            f"/v1/domains/{encode_path(domain_id)}/stats/hourly",
            params=params,
        )

    def isp(
        self,
        domain_id: str,
        params: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return self._request(
            "GET",
            f"/v1/domains/{encode_path(domain_id)}/stats/isp",
            params=params,
        )


class AsyncStatsResource(AsyncResource):
    async def aggregate(
        self,
        domain_id: str,
        params: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return await self._request(
            "GET",
            f"/v1/domains/{encode_path(domain_id)}/stats",
            params=params,
        )

    async def daily(
        self,
        domain_id: str,
        params: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return await self._request(
            "GET",
            f"/v1/domains/{encode_path(domain_id)}/stats/daily",
            params=params,
        )

    async def hourly(
        self,
        domain_id: str,
        params: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return await self._request(
            "GET",
            f"/v1/domains/{encode_path(domain_id)}/stats/hourly",
            params=params,
        )

    async def isp(
        self,
        domain_id: str,
        params: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return await self._request(
            "GET",
            f"/v1/domains/{encode_path(domain_id)}/stats/isp",
            params=params,
        )

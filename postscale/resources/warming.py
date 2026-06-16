from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types import PostscaleResult
from ._base import AsyncResource, SyncResource, encode_path


class WarmingResource(SyncResource):
    def get_status(self, domain_id: str) -> PostscaleResult[Any]:
        return self._request("GET", f"/v1/domains/{encode_path(domain_id)}/warming")

    def history(
        self,
        domain_id: str,
        params: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return self._request(
            "GET",
            f"/v1/domains/{encode_path(domain_id)}/warming/history",
            params=params,
        )

    def start(
        self,
        domain_id: str,
        request: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return self._request(
            "POST",
            f"/v1/domains/{encode_path(domain_id)}/warming/start",
            json=dict(request or {}),
        )

    def pause(
        self,
        domain_id: str,
        request: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return self._request(
            "POST",
            f"/v1/domains/{encode_path(domain_id)}/warming/pause",
            json=dict(request or {}),
        )

    def resume(
        self,
        domain_id: str,
        request: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return self._request(
            "POST",
            f"/v1/domains/{encode_path(domain_id)}/warming/resume",
            json=dict(request or {}),
        )


class AsyncWarmingResource(AsyncResource):
    async def get_status(self, domain_id: str) -> PostscaleResult[Any]:
        return await self._request("GET", f"/v1/domains/{encode_path(domain_id)}/warming")

    async def history(
        self,
        domain_id: str,
        params: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return await self._request(
            "GET",
            f"/v1/domains/{encode_path(domain_id)}/warming/history",
            params=params,
        )

    async def start(
        self,
        domain_id: str,
        request: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return await self._request(
            "POST",
            f"/v1/domains/{encode_path(domain_id)}/warming/start",
            json=dict(request or {}),
        )

    async def pause(
        self,
        domain_id: str,
        request: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return await self._request(
            "POST",
            f"/v1/domains/{encode_path(domain_id)}/warming/pause",
            json=dict(request or {}),
        )

    async def resume(
        self,
        domain_id: str,
        request: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return await self._request(
            "POST",
            f"/v1/domains/{encode_path(domain_id)}/warming/resume",
            json=dict(request or {}),
        )

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types import PostscaleResult
from ._base import AsyncResource, SyncResource, encode_path


class DomainsResource(SyncResource):
    def create(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request("POST", "/v1/domains", json=dict(request))

    def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return self._request("GET", "/v1/domains", params=params)

    def get(self, domain_id: str) -> PostscaleResult[Any]:
        return self._request("GET", f"/v1/domains/{encode_path(domain_id)}")

    def update(self, domain_id: str, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request("PUT", f"/v1/domains/{encode_path(domain_id)}", json=dict(request))

    def delete(self, domain_id: str) -> PostscaleResult[Any]:
        return self._request("DELETE", f"/v1/domains/{encode_path(domain_id)}")

    def verify(self, domain_id: str) -> PostscaleResult[Any]:
        return self._request("POST", f"/v1/domains/{encode_path(domain_id)}/verify")

    def dns(self, domain_id: str) -> PostscaleResult[Any]:
        return self._request("GET", f"/v1/domains/{encode_path(domain_id)}/dns")


class AsyncDomainsResource(AsyncResource):
    async def create(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request("POST", "/v1/domains", json=dict(request))

    async def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return await self._request("GET", "/v1/domains", params=params)

    async def get(self, domain_id: str) -> PostscaleResult[Any]:
        return await self._request("GET", f"/v1/domains/{encode_path(domain_id)}")

    async def update(self, domain_id: str, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request(
            "PUT",
            f"/v1/domains/{encode_path(domain_id)}",
            json=dict(request),
        )

    async def delete(self, domain_id: str) -> PostscaleResult[Any]:
        return await self._request("DELETE", f"/v1/domains/{encode_path(domain_id)}")

    async def verify(self, domain_id: str) -> PostscaleResult[Any]:
        return await self._request("POST", f"/v1/domains/{encode_path(domain_id)}/verify")

    async def dns(self, domain_id: str) -> PostscaleResult[Any]:
        return await self._request("GET", f"/v1/domains/{encode_path(domain_id)}/dns")

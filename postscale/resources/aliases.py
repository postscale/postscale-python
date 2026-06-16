from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types import PostscaleResult
from ._base import AsyncResource, SyncResource, encode_path


class AliasesResource(SyncResource):
    def create(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request("POST", "/v1/aliases", json=dict(request))

    def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return self._request("GET", "/v1/aliases", params=params)

    def get(self, alias_id: str) -> PostscaleResult[Any]:
        return self._request("GET", f"/v1/aliases/{encode_path(alias_id)}")

    def update(self, alias_id: str, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request("PATCH", f"/v1/aliases/{encode_path(alias_id)}", json=dict(request))

    def delete(self, alias_id: str) -> PostscaleResult[Any]:
        return self._request("DELETE", f"/v1/aliases/{encode_path(alias_id)}")


class AsyncAliasesResource(AsyncResource):
    async def create(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request("POST", "/v1/aliases", json=dict(request))

    async def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return await self._request("GET", "/v1/aliases", params=params)

    async def get(self, alias_id: str) -> PostscaleResult[Any]:
        return await self._request("GET", f"/v1/aliases/{encode_path(alias_id)}")

    async def update(self, alias_id: str, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request(
            "PATCH",
            f"/v1/aliases/{encode_path(alias_id)}",
            json=dict(request),
        )

    async def delete(self, alias_id: str) -> PostscaleResult[Any]:
        return await self._request("DELETE", f"/v1/aliases/{encode_path(alias_id)}")

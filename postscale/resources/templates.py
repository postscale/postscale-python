from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types import PostscaleResult
from ._base import AsyncResource, SyncResource, encode_path


class TemplatesResource(SyncResource):
    def create(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request("POST", "/v1/templates", json=dict(request))

    def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return self._request("GET", "/v1/templates", params=params)

    def get(self, template_id: str) -> PostscaleResult[Any]:
        return self._request("GET", f"/v1/templates/{encode_path(template_id)}")

    def update(self, template_id: str, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request(
            "PUT",
            f"/v1/templates/{encode_path(template_id)}",
            json=dict(request),
        )

    def delete(self, template_id: str) -> PostscaleResult[Any]:
        return self._request("DELETE", f"/v1/templates/{encode_path(template_id)}")

    def preview(self, template_id: str, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request(
            "POST",
            f"/v1/templates/{encode_path(template_id)}/preview",
            json=dict(request),
        )


class AsyncTemplatesResource(AsyncResource):
    async def create(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request("POST", "/v1/templates", json=dict(request))

    async def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return await self._request("GET", "/v1/templates", params=params)

    async def get(self, template_id: str) -> PostscaleResult[Any]:
        return await self._request("GET", f"/v1/templates/{encode_path(template_id)}")

    async def update(self, template_id: str, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request(
            "PUT",
            f"/v1/templates/{encode_path(template_id)}",
            json=dict(request),
        )

    async def delete(self, template_id: str) -> PostscaleResult[Any]:
        return await self._request("DELETE", f"/v1/templates/{encode_path(template_id)}")

    async def preview(self, template_id: str, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request(
            "POST",
            f"/v1/templates/{encode_path(template_id)}/preview",
            json=dict(request),
        )

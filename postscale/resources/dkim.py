from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types import PostscaleResult
from ._base import AsyncResource, SyncResource, encode_path


class DKIMResource(SyncResource):
    def generate(
        self,
        domain_id: str,
        request: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return self._request(
            "POST",
            f"/v1/domains/{encode_path(domain_id)}/dkim",
            json=dict(request or {}),
        )

    def list(self, domain_id: str) -> PostscaleResult[Any]:
        return self._request("GET", f"/v1/domains/{encode_path(domain_id)}/dkim")

    def rotate(self, domain_id: str, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request(
            "POST",
            f"/v1/domains/{encode_path(domain_id)}/dkim/rotate",
            json=dict(request),
        )

    def deactivate(self, domain_id: str, selector: str) -> PostscaleResult[Any]:
        return self._request(
            "DELETE",
            f"/v1/domains/{encode_path(domain_id)}/dkim/{encode_path(selector)}",
        )


class AsyncDKIMResource(AsyncResource):
    async def generate(
        self,
        domain_id: str,
        request: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        return await self._request(
            "POST",
            f"/v1/domains/{encode_path(domain_id)}/dkim",
            json=dict(request or {}),
        )

    async def list(self, domain_id: str) -> PostscaleResult[Any]:
        return await self._request("GET", f"/v1/domains/{encode_path(domain_id)}/dkim")

    async def rotate(self, domain_id: str, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request(
            "POST",
            f"/v1/domains/{encode_path(domain_id)}/dkim/rotate",
            json=dict(request),
        )

    async def deactivate(self, domain_id: str, selector: str) -> PostscaleResult[Any]:
        return await self._request(
            "DELETE",
            f"/v1/domains/{encode_path(domain_id)}/dkim/{encode_path(selector)}",
        )

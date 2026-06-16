from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types import PostscaleResult
from ._base import AsyncResource, SyncResource


class TrustResource(SyncResource):
    def get_review_request(self) -> PostscaleResult[Any]:
        return self._request("GET", "/v1/trust/review-request")

    def create_review_request(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request("POST", "/v1/trust/review-request", json=dict(request))


class AsyncTrustResource(AsyncResource):
    async def get_review_request(self) -> PostscaleResult[Any]:
        return await self._request("GET", "/v1/trust/review-request")

    async def create_review_request(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request("POST", "/v1/trust/review-request", json=dict(request))

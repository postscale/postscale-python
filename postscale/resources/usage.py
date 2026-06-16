from __future__ import annotations

from typing import Any

from ..types import PostscaleResult
from ._base import AsyncResource, SyncResource


class UsageResource(SyncResource):
    def summary(self) -> PostscaleResult[Any]:
        return self._request("GET", "/v1/usage/summary")


class AsyncUsageResource(AsyncResource):
    async def summary(self) -> PostscaleResult[Any]:
        return await self._request("GET", "/v1/usage/summary")

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types import PostscaleResult
from ._base import AsyncResource, SyncResource, encode_path


class SuppressionsResource(SyncResource):
    def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return self._request("GET", "/v1/suppressions", params=params)

    def add(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request("POST", "/v1/suppressions", json=dict(request))

    def check(self, params: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request("GET", "/v1/suppressions/check", params=params)

    def remove(self, identifier: str) -> PostscaleResult[Any]:
        return self._request("DELETE", f"/v1/suppressions/{encode_path(identifier)}")

    def import_preview(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request("POST", "/v1/imports/suppressions/preview", json=dict(request))

    def import_job(self, job_id: str) -> PostscaleResult[Any]:
        return self._request("GET", f"/v1/imports/suppressions/jobs/{encode_path(job_id)}")

    def commit_import(self, job_id: str) -> PostscaleResult[Any]:
        return self._request("POST", f"/v1/imports/suppressions/jobs/{encode_path(job_id)}/commit")


class AsyncSuppressionsResource(AsyncResource):
    async def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return await self._request("GET", "/v1/suppressions", params=params)

    async def add(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request("POST", "/v1/suppressions", json=dict(request))

    async def check(self, params: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request("GET", "/v1/suppressions/check", params=params)

    async def remove(self, identifier: str) -> PostscaleResult[Any]:
        return await self._request("DELETE", f"/v1/suppressions/{encode_path(identifier)}")

    async def import_preview(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request("POST", "/v1/imports/suppressions/preview", json=dict(request))

    async def import_job(self, job_id: str) -> PostscaleResult[Any]:
        return await self._request("GET", f"/v1/imports/suppressions/jobs/{encode_path(job_id)}")

    async def commit_import(self, job_id: str) -> PostscaleResult[Any]:
        return await self._request(
            "POST",
            f"/v1/imports/suppressions/jobs/{encode_path(job_id)}/commit",
        )

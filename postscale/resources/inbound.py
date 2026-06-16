from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types import PostscaleResult
from ._base import AsyncResource, SyncResource, encode_path


class InboundResource(SyncResource):
    def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return self._request("GET", "/v1/inbound-emails", params=params)

    def get(self, email_id: str) -> PostscaleResult[Any]:
        return self._request("GET", f"/v1/inbound-emails/{encode_path(email_id)}")

    def download_attachment(self, email_id: str, attachment_id: str) -> PostscaleResult[Any]:
        return self._request(
            "GET",
            f"/v1/inbound-emails/{encode_path(email_id)}/attachments/"
            f"{encode_path(attachment_id)}/download",
            parse_as="bytes",
        )


class AsyncInboundResource(AsyncResource):
    async def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return await self._request("GET", "/v1/inbound-emails", params=params)

    async def get(self, email_id: str) -> PostscaleResult[Any]:
        return await self._request("GET", f"/v1/inbound-emails/{encode_path(email_id)}")

    async def download_attachment(self, email_id: str, attachment_id: str) -> PostscaleResult[Any]:
        return await self._request(
            "GET",
            f"/v1/inbound-emails/{encode_path(email_id)}/attachments/"
            f"{encode_path(attachment_id)}/download",
            parse_as="bytes",
        )

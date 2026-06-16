from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..attachments import validate_attachments
from ..types import PostscaleResult
from ._base import AsyncResource, SyncResource, encode_path


class EmailsResource(SyncResource):
    def send(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        body = dict(request)
        validate_attachments(body.get("attachments"))
        return self._request("POST", "/v1/send", json=body)

    def send_batch(
        self,
        request: Mapping[str, Any] | list[Mapping[str, Any]],
    ) -> PostscaleResult[Any]:
        body = {"emails": request} if isinstance(request, list) else dict(request)
        for email in body.get("emails", []):
            validate_attachments(email.get("attachments"))
        return self._request("POST", "/v1/send/batch", json=body)

    def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return self._request("GET", "/v1/emails", params=params)

    def get(self, email_id: str) -> PostscaleResult[Any]:
        return self._request("GET", f"/v1/emails/{encode_path(email_id)}")

    def list_events(self, email_id: str) -> PostscaleResult[Any]:
        return self._request("GET", f"/v1/emails/{encode_path(email_id)}/events")


class AsyncEmailsResource(AsyncResource):
    async def send(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        body = dict(request)
        validate_attachments(body.get("attachments"))
        return await self._request("POST", "/v1/send", json=body)

    async def send_batch(
        self,
        request: Mapping[str, Any] | list[Mapping[str, Any]],
    ) -> PostscaleResult[Any]:
        body = {"emails": request} if isinstance(request, list) else dict(request)
        for email in body.get("emails", []):
            validate_attachments(email.get("attachments"))
        return await self._request("POST", "/v1/send/batch", json=body)

    async def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return await self._request("GET", "/v1/emails", params=params)

    async def get(self, email_id: str) -> PostscaleResult[Any]:
        return await self._request("GET", f"/v1/emails/{encode_path(email_id)}")

    async def list_events(self, email_id: str) -> PostscaleResult[Any]:
        return await self._request("GET", f"/v1/emails/{encode_path(email_id)}/events")

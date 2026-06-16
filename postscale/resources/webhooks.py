from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from ..types import PostscaleResult
from ..webhook_verification import WebhookVerificationResult, verify_webhook_signature
from ._base import AsyncResource, SyncResource, encode_path


class WebhooksResource(SyncResource):
    def create(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return self._request("POST", "/v1/webhooks", json=dict(request))

    def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return self._request("GET", "/v1/webhooks", params=params)

    def delete(self, webhook_id: str) -> PostscaleResult[Any]:
        return self._request("DELETE", f"/v1/webhooks/{encode_path(webhook_id)}")

    def deliveries(
        self,
        webhook_id: str | None = None,
        params: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        if webhook_id is None:
            return self._request("GET", "/v1/webhook-deliveries", params=params)
        return self._request(
            "GET",
            f"/v1/webhooks/{encode_path(webhook_id)}/deliveries",
            params=params,
        )

    def rotate_secret(self, webhook_id: str) -> PostscaleResult[Any]:
        return self._request("POST", f"/v1/webhooks/{encode_path(webhook_id)}/rotate")

    @staticmethod
    def verify_signature(
        body: str | bytes | bytearray | memoryview,
        header: str | None,
        secrets: str | Sequence[str],
        *,
        now: int | None = None,
        tolerance_seconds: int = 300,
    ) -> WebhookVerificationResult:
        return verify_webhook_signature(
            body,
            header,
            secrets,
            now=now,
            tolerance_seconds=tolerance_seconds,
        )


class AsyncWebhooksResource(AsyncResource):
    async def create(self, request: Mapping[str, Any]) -> PostscaleResult[Any]:
        return await self._request("POST", "/v1/webhooks", json=dict(request))

    async def list(self, params: Mapping[str, Any] | None = None) -> PostscaleResult[Any]:
        return await self._request("GET", "/v1/webhooks", params=params)

    async def delete(self, webhook_id: str) -> PostscaleResult[Any]:
        return await self._request("DELETE", f"/v1/webhooks/{encode_path(webhook_id)}")

    async def deliveries(
        self,
        webhook_id: str | None = None,
        params: Mapping[str, Any] | None = None,
    ) -> PostscaleResult[Any]:
        if webhook_id is None:
            return await self._request("GET", "/v1/webhook-deliveries", params=params)
        return await self._request(
            "GET",
            f"/v1/webhooks/{encode_path(webhook_id)}/deliveries",
            params=params,
        )

    async def rotate_secret(self, webhook_id: str) -> PostscaleResult[Any]:
        return await self._request("POST", f"/v1/webhooks/{encode_path(webhook_id)}/rotate")

    @staticmethod
    def verify_signature(
        body: str | bytes | bytearray | memoryview,
        header: str | None,
        secrets: str | Sequence[str],
        *,
        now: int | None = None,
        tolerance_seconds: int = 300,
    ) -> WebhookVerificationResult:
        return verify_webhook_signature(
            body,
            header,
            secrets,
            now=now,
            tolerance_seconds=tolerance_seconds,
        )

from __future__ import annotations

from typing import Any, Dict, Optional, Union

from .._http import HTTPClient
from ..types import APIResponse, PaginatedResponse
from ..webhook_verification import verify_signature


class WebhooksResource:
    """Synchronous resource for the Webhooks API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def create(
        self,
        *,
        webhook_url: str,
        domain_id: Optional[str] = None,
        domain: Optional[str] = None,
        match_pattern: Optional[str] = None,
        secret_key: Optional[str] = None,
        active: Optional[bool] = None,
    ) -> APIResponse:
        """Create a new webhook.

        Args:
            webhook_url: The URL to receive webhook events.
            domain_id: Scope the webhook to a specific domain by ID.
            domain: Scope the webhook to a specific domain by name.
            match_pattern: Pattern to match incoming email addresses.
            secret_key: Secret key for signing webhook payloads.
            active: Whether the webhook is active.

        Returns:
            APIResponse with the created webhook details.
        """
        body: Dict[str, Any] = {"webhook_url": webhook_url}
        if domain_id is not None:
            body["domain_id"] = domain_id
        if domain is not None:
            body["domain"] = domain
        if match_pattern is not None:
            body["match_pattern"] = match_pattern
        if secret_key is not None:
            body["secret_key"] = secret_key
        if active is not None:
            body["active"] = active
        return self._http.request("POST", "/v1/webhooks", json=body)

    def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> PaginatedResponse:
        """List webhooks.

        Args:
            limit: Maximum number of results to return.
            offset: Number of results to skip.

        Returns:
            PaginatedResponse containing the list of webhooks.
        """
        params: Dict[str, Any] = {"limit": limit, "offset": offset}
        return self._http.request("GET", "/v1/webhooks", params=params, paginated=True)  # type: ignore[return-value]

    def get(self, webhook_id: str) -> APIResponse:
        """Get a webhook by ID.

        Args:
            webhook_id: The webhook identifier.

        Returns:
            APIResponse with the webhook details.
        """
        return self._http.request("GET", f"/v1/webhooks/{webhook_id}")

    def update(
        self,
        webhook_id: str,
        *,
        webhook_url: Optional[str] = None,
        domain_id: Optional[str] = None,
        domain: Optional[str] = None,
        match_pattern: Optional[str] = None,
        secret_key: Optional[str] = None,
        active: Optional[bool] = None,
    ) -> APIResponse:
        """Update a webhook.

        Args:
            webhook_id: The webhook identifier.
            webhook_url: Updated webhook URL.
            domain_id: Updated domain ID scope.
            domain: Updated domain name scope.
            match_pattern: Updated match pattern.
            secret_key: Updated secret key.
            active: Updated active state.

        Returns:
            APIResponse with the updated webhook details.
        """
        body: Dict[str, Any] = {}
        if webhook_url is not None:
            body["webhook_url"] = webhook_url
        if domain_id is not None:
            body["domain_id"] = domain_id
        if domain is not None:
            body["domain"] = domain
        if match_pattern is not None:
            body["match_pattern"] = match_pattern
        if secret_key is not None:
            body["secret_key"] = secret_key
        if active is not None:
            body["active"] = active
        return self._http.request("PATCH", f"/v1/webhooks/{webhook_id}", json=body)

    def delete(self, webhook_id: str) -> APIResponse:
        """Delete a webhook.

        Args:
            webhook_id: The webhook identifier.

        Returns:
            APIResponse (empty on success).
        """
        return self._http.request("DELETE", f"/v1/webhooks/{webhook_id}")

    @staticmethod
    def verify(
        body: Union[str, bytes],
        signature: str,
        secret: str,
        *,
        tolerance: Optional[int] = 300,
    ) -> bool:
        """Verify a webhook signature.

        This is a static method that can be called without a client instance:
        ``Postscale.webhooks.verify(body, signature, secret)``

        Args:
            body: The raw request body.
            signature: The signature from the ``X-Postscale-Signature`` header.
            secret: The webhook secret key.
            tolerance: Maximum age in seconds (default 300). Set to ``None``
                to disable timestamp checking.

        Returns:
            ``True`` if the signature is valid.

        Raises:
            WebhookVerificationError: If verification fails.
        """
        return verify_signature(body, signature, secret, tolerance=tolerance)


class AsyncWebhooksResource:
    """Asynchronous resource for the Webhooks API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def create(
        self,
        *,
        webhook_url: str,
        domain_id: Optional[str] = None,
        domain: Optional[str] = None,
        match_pattern: Optional[str] = None,
        secret_key: Optional[str] = None,
        active: Optional[bool] = None,
    ) -> APIResponse:
        """Create a webhook (async). See ``WebhooksResource.create()``."""
        body: Dict[str, Any] = {"webhook_url": webhook_url}
        if domain_id is not None:
            body["domain_id"] = domain_id
        if domain is not None:
            body["domain"] = domain
        if match_pattern is not None:
            body["match_pattern"] = match_pattern
        if secret_key is not None:
            body["secret_key"] = secret_key
        if active is not None:
            body["active"] = active
        return await self._http.arequest("POST", "/v1/webhooks", json=body)

    async def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> PaginatedResponse:
        """List webhooks (async). See ``WebhooksResource.list()``."""
        params: Dict[str, Any] = {"limit": limit, "offset": offset}
        return await self._http.arequest("GET", "/v1/webhooks", params=params, paginated=True)  # type: ignore[return-value]

    async def get(self, webhook_id: str) -> APIResponse:
        """Get a webhook (async). See ``WebhooksResource.get()``."""
        return await self._http.arequest("GET", f"/v1/webhooks/{webhook_id}")

    async def update(
        self,
        webhook_id: str,
        *,
        webhook_url: Optional[str] = None,
        domain_id: Optional[str] = None,
        domain: Optional[str] = None,
        match_pattern: Optional[str] = None,
        secret_key: Optional[str] = None,
        active: Optional[bool] = None,
    ) -> APIResponse:
        """Update a webhook (async). See ``WebhooksResource.update()``."""
        body: Dict[str, Any] = {}
        if webhook_url is not None:
            body["webhook_url"] = webhook_url
        if domain_id is not None:
            body["domain_id"] = domain_id
        if domain is not None:
            body["domain"] = domain
        if match_pattern is not None:
            body["match_pattern"] = match_pattern
        if secret_key is not None:
            body["secret_key"] = secret_key
        if active is not None:
            body["active"] = active
        return await self._http.arequest("PATCH", f"/v1/webhooks/{webhook_id}", json=body)

    async def delete(self, webhook_id: str) -> APIResponse:
        """Delete a webhook (async). See ``WebhooksResource.delete()``."""
        return await self._http.arequest("DELETE", f"/v1/webhooks/{webhook_id}")

    @staticmethod
    def verify(
        body: Union[str, bytes],
        signature: str,
        secret: str,
        *,
        tolerance: Optional[int] = 300,
    ) -> bool:
        """Verify a webhook signature (static). See ``WebhooksResource.verify()``."""
        return verify_signature(body, signature, secret, tolerance=tolerance)

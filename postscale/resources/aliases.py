from __future__ import annotations

from typing import Any, Dict, Optional

from .._http import HTTPClient
from ..types import APIResponse, PaginatedResponse


class AliasesResource:
    """Synchronous resource for the Aliases API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def create(
        self,
        *,
        domain_id: str,
        address: str,
        forward_to: Optional[str] = None,
        action: Optional[str] = None,
        webhook_id: Optional[str] = None,
        is_masked: Optional[bool] = None,
        masked_description: Optional[str] = None,
    ) -> APIResponse:
        """Create a new alias.

        Args:
            domain_id: The domain identifier.
            address: The alias address (local part, e.g., ``info``).
            forward_to: Email address to forward incoming mail to.
            action: Action to take on incoming mail.
            webhook_id: Webhook to trigger on incoming mail.
            is_masked: Whether this is a masked/anonymous alias.
            masked_description: Description for masked aliases.

        Returns:
            APIResponse with the created alias details.
        """
        body: Dict[str, Any] = {
            "domain_id": domain_id,
            "address": address,
        }
        if forward_to is not None:
            body["forward_to"] = forward_to
        if action is not None:
            body["action"] = action
        if webhook_id is not None:
            body["webhook_id"] = webhook_id
        if is_masked is not None:
            body["is_masked"] = is_masked
        if masked_description is not None:
            body["masked_description"] = masked_description
        return self._http.request("POST", "/v1/aliases", json=body)

    def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        domain_id: Optional[str] = None,
    ) -> PaginatedResponse:
        """List aliases.

        Args:
            limit: Maximum number of results to return.
            offset: Number of results to skip.
            domain_id: Filter by domain ID.

        Returns:
            PaginatedResponse containing the list of aliases.
        """
        params: Dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "domain_id": domain_id,
        }
        return self._http.request("GET", "/v1/aliases", params=params, paginated=True)  # type: ignore[return-value]

    def get(self, alias_id: str) -> APIResponse:
        """Get an alias by ID.

        Args:
            alias_id: The alias identifier.

        Returns:
            APIResponse with the alias details.
        """
        return self._http.request("GET", f"/v1/aliases/{alias_id}")

    def update(
        self,
        alias_id: str,
        *,
        forward_to: Optional[str] = None,
        action: Optional[str] = None,
        webhook_id: Optional[str] = None,
        is_masked: Optional[bool] = None,
        masked_description: Optional[str] = None,
    ) -> APIResponse:
        """Update an alias.

        Args:
            alias_id: The alias identifier.
            forward_to: Updated forwarding address.
            action: Updated action.
            webhook_id: Updated webhook ID.
            is_masked: Updated masked flag.
            masked_description: Updated masked description.

        Returns:
            APIResponse with the updated alias details.
        """
        body: Dict[str, Any] = {}
        if forward_to is not None:
            body["forward_to"] = forward_to
        if action is not None:
            body["action"] = action
        if webhook_id is not None:
            body["webhook_id"] = webhook_id
        if is_masked is not None:
            body["is_masked"] = is_masked
        if masked_description is not None:
            body["masked_description"] = masked_description
        return self._http.request("PATCH", f"/v1/aliases/{alias_id}", json=body)

    def delete(self, alias_id: str) -> APIResponse:
        """Delete an alias.

        Args:
            alias_id: The alias identifier.

        Returns:
            APIResponse (empty on success).
        """
        return self._http.request("DELETE", f"/v1/aliases/{alias_id}")


class AsyncAliasesResource:
    """Asynchronous resource for the Aliases API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def create(
        self,
        *,
        domain_id: str,
        address: str,
        forward_to: Optional[str] = None,
        action: Optional[str] = None,
        webhook_id: Optional[str] = None,
        is_masked: Optional[bool] = None,
        masked_description: Optional[str] = None,
    ) -> APIResponse:
        """Create a new alias (async). See ``AliasesResource.create()``."""
        body: Dict[str, Any] = {
            "domain_id": domain_id,
            "address": address,
        }
        if forward_to is not None:
            body["forward_to"] = forward_to
        if action is not None:
            body["action"] = action
        if webhook_id is not None:
            body["webhook_id"] = webhook_id
        if is_masked is not None:
            body["is_masked"] = is_masked
        if masked_description is not None:
            body["masked_description"] = masked_description
        return await self._http.arequest("POST", "/v1/aliases", json=body)

    async def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        domain_id: Optional[str] = None,
    ) -> PaginatedResponse:
        """List aliases (async). See ``AliasesResource.list()``."""
        params: Dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "domain_id": domain_id,
        }
        return await self._http.arequest("GET", "/v1/aliases", params=params, paginated=True)  # type: ignore[return-value]

    async def get(self, alias_id: str) -> APIResponse:
        """Get an alias by ID (async). See ``AliasesResource.get()``."""
        return await self._http.arequest("GET", f"/v1/aliases/{alias_id}")

    async def update(
        self,
        alias_id: str,
        *,
        forward_to: Optional[str] = None,
        action: Optional[str] = None,
        webhook_id: Optional[str] = None,
        is_masked: Optional[bool] = None,
        masked_description: Optional[str] = None,
    ) -> APIResponse:
        """Update an alias (async). See ``AliasesResource.update()``."""
        body: Dict[str, Any] = {}
        if forward_to is not None:
            body["forward_to"] = forward_to
        if action is not None:
            body["action"] = action
        if webhook_id is not None:
            body["webhook_id"] = webhook_id
        if is_masked is not None:
            body["is_masked"] = is_masked
        if masked_description is not None:
            body["masked_description"] = masked_description
        return await self._http.arequest("PATCH", f"/v1/aliases/{alias_id}", json=body)

    async def delete(self, alias_id: str) -> APIResponse:
        """Delete an alias (async). See ``AliasesResource.delete()``."""
        return await self._http.arequest("DELETE", f"/v1/aliases/{alias_id}")

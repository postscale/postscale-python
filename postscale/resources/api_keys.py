from __future__ import annotations

from typing import Any, Dict, List, Optional

from .._http import HTTPClient
from ..types import APIResponse, PaginatedResponse


class APIKeysResource:
    """Synchronous resource for the API Keys API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def create(
        self,
        *,
        name: str,
        environment: Optional[str] = None,
        expires_in: Optional[str] = None,
        scopes: Optional[List[str]] = None,
    ) -> APIResponse:
        """Create a new API key.

        Args:
            name: A human-readable name for the key.
            environment: The environment (e.g., ``live``, ``test``).
            expires_in: Expiration duration (e.g., ``30d``, ``1y``).
            scopes: List of permission scopes for the key.

        Returns:
            APIResponse with the created API key details, including the
            full key value (only shown once).
        """
        body: Dict[str, Any] = {"name": name}
        if environment is not None:
            body["environment"] = environment
        if expires_in is not None:
            body["expires_in"] = expires_in
        if scopes is not None:
            body["scopes"] = scopes
        return self._http.request("POST", "/v1/api-keys", json=body)

    def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> PaginatedResponse:
        """List API keys.

        Args:
            limit: Maximum number of results to return.
            offset: Number of results to skip.

        Returns:
            PaginatedResponse containing the list of API keys.
        """
        params: Dict[str, Any] = {"limit": limit, "offset": offset}
        return self._http.request("GET", "/v1/api-keys", params=params, paginated=True)  # type: ignore[return-value]

    def get(self, key_id: str) -> APIResponse:
        """Get an API key by ID.

        Args:
            key_id: The API key identifier.

        Returns:
            APIResponse with the API key details.
        """
        return self._http.request("GET", f"/v1/api-keys/{key_id}")

    def update(
        self,
        key_id: str,
        *,
        name: Optional[str] = None,
        scopes: Optional[List[str]] = None,
    ) -> APIResponse:
        """Update an API key.

        Args:
            key_id: The API key identifier.
            name: Updated name.
            scopes: Updated scopes.

        Returns:
            APIResponse with the updated API key details.
        """
        body: Dict[str, Any] = {}
        if name is not None:
            body["name"] = name
        if scopes is not None:
            body["scopes"] = scopes
        return self._http.request("PUT", f"/v1/api-keys/{key_id}", json=body)

    def revoke(self, key_id: str) -> APIResponse:
        """Revoke (delete) an API key.

        Args:
            key_id: The API key identifier.

        Returns:
            APIResponse (empty on success).
        """
        return self._http.request("DELETE", f"/v1/api-keys/{key_id}")


class AsyncAPIKeysResource:
    """Asynchronous resource for the API Keys API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def create(
        self,
        *,
        name: str,
        environment: Optional[str] = None,
        expires_in: Optional[str] = None,
        scopes: Optional[List[str]] = None,
    ) -> APIResponse:
        """Create an API key (async). See ``APIKeysResource.create()``."""
        body: Dict[str, Any] = {"name": name}
        if environment is not None:
            body["environment"] = environment
        if expires_in is not None:
            body["expires_in"] = expires_in
        if scopes is not None:
            body["scopes"] = scopes
        return await self._http.arequest("POST", "/v1/api-keys", json=body)

    async def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> PaginatedResponse:
        """List API keys (async). See ``APIKeysResource.list()``."""
        params: Dict[str, Any] = {"limit": limit, "offset": offset}
        return await self._http.arequest("GET", "/v1/api-keys", params=params, paginated=True)  # type: ignore[return-value]

    async def get(self, key_id: str) -> APIResponse:
        """Get an API key (async). See ``APIKeysResource.get()``."""
        return await self._http.arequest("GET", f"/v1/api-keys/{key_id}")

    async def update(
        self,
        key_id: str,
        *,
        name: Optional[str] = None,
        scopes: Optional[List[str]] = None,
    ) -> APIResponse:
        """Update an API key (async). See ``APIKeysResource.update()``."""
        body: Dict[str, Any] = {}
        if name is not None:
            body["name"] = name
        if scopes is not None:
            body["scopes"] = scopes
        return await self._http.arequest("PUT", f"/v1/api-keys/{key_id}", json=body)

    async def revoke(self, key_id: str) -> APIResponse:
        """Revoke an API key (async). See ``APIKeysResource.revoke()``."""
        return await self._http.arequest("DELETE", f"/v1/api-keys/{key_id}")

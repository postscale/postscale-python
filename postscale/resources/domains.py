from __future__ import annotations

from typing import Any, Dict, Optional

from .._http import HTTPClient
from ..types import APIResponse, PaginatedResponse


class DomainsResource:
    """Synchronous resource for the Domains API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def create(
        self,
        *,
        domain: str,
        type: Optional[str] = None,
        catch_all_enabled: Optional[bool] = None,
    ) -> APIResponse:
        """Create a new domain.

        Args:
            domain: The domain name (e.g., ``example.com``).
            type: Domain type.
            catch_all_enabled: Whether to enable catch-all for the domain.

        Returns:
            APIResponse with the created domain details.
        """
        body: Dict[str, Any] = {"domain": domain}
        if type is not None:
            body["type"] = type
        if catch_all_enabled is not None:
            body["catch_all_enabled"] = catch_all_enabled
        return self._http.request("POST", "/v1/domains", json=body)

    def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> PaginatedResponse:
        """List all domains.

        Args:
            limit: Maximum number of results to return.
            offset: Number of results to skip.

        Returns:
            PaginatedResponse containing the list of domains.
        """
        params: Dict[str, Any] = {"limit": limit, "offset": offset}
        return self._http.request("GET", "/v1/domains", params=params, paginated=True)  # type: ignore[return-value]

    def get(self, domain_id: str) -> APIResponse:
        """Get a domain by ID.

        Args:
            domain_id: The domain identifier.

        Returns:
            APIResponse with the domain details.
        """
        return self._http.request("GET", f"/v1/domains/{domain_id}")

    def update(
        self,
        domain_id: str,
        *,
        type: Optional[str] = None,
        catch_all_enabled: Optional[bool] = None,
        active: Optional[bool] = None,
    ) -> APIResponse:
        """Update a domain.

        Args:
            domain_id: The domain identifier.
            type: Updated domain type.
            catch_all_enabled: Updated catch-all setting.
            active: Whether the domain is active.

        Returns:
            APIResponse with the updated domain details.
        """
        body: Dict[str, Any] = {}
        if type is not None:
            body["type"] = type
        if catch_all_enabled is not None:
            body["catch_all_enabled"] = catch_all_enabled
        if active is not None:
            body["active"] = active
        return self._http.request("PUT", f"/v1/domains/{domain_id}", json=body)

    def delete(self, domain_id: str) -> APIResponse:
        """Delete a domain.

        Args:
            domain_id: The domain identifier.

        Returns:
            APIResponse (empty on success).
        """
        return self._http.request("DELETE", f"/v1/domains/{domain_id}")

    def verify(self, domain_id: str) -> APIResponse:
        """Verify DNS configuration for a domain.

        Args:
            domain_id: The domain identifier.

        Returns:
            APIResponse with the verification result.
        """
        return self._http.request("POST", f"/v1/domains/{domain_id}/verify")

    def dns_records(self, domain_id: str) -> APIResponse:
        """Get the DNS records required for a domain.

        Args:
            domain_id: The domain identifier.

        Returns:
            APIResponse with the list of DNS records.
        """
        return self._http.request("GET", f"/v1/domains/{domain_id}/dns")


class AsyncDomainsResource:
    """Asynchronous resource for the Domains API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def create(
        self,
        *,
        domain: str,
        type: Optional[str] = None,
        catch_all_enabled: Optional[bool] = None,
    ) -> APIResponse:
        """Create a new domain (async). See ``DomainsResource.create()``."""
        body: Dict[str, Any] = {"domain": domain}
        if type is not None:
            body["type"] = type
        if catch_all_enabled is not None:
            body["catch_all_enabled"] = catch_all_enabled
        return await self._http.arequest("POST", "/v1/domains", json=body)

    async def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> PaginatedResponse:
        """List all domains (async). See ``DomainsResource.list()``."""
        params: Dict[str, Any] = {"limit": limit, "offset": offset}
        return await self._http.arequest("GET", "/v1/domains", params=params, paginated=True)  # type: ignore[return-value]

    async def get(self, domain_id: str) -> APIResponse:
        """Get a domain by ID (async). See ``DomainsResource.get()``."""
        return await self._http.arequest("GET", f"/v1/domains/{domain_id}")

    async def update(
        self,
        domain_id: str,
        *,
        type: Optional[str] = None,
        catch_all_enabled: Optional[bool] = None,
        active: Optional[bool] = None,
    ) -> APIResponse:
        """Update a domain (async). See ``DomainsResource.update()``."""
        body: Dict[str, Any] = {}
        if type is not None:
            body["type"] = type
        if catch_all_enabled is not None:
            body["catch_all_enabled"] = catch_all_enabled
        if active is not None:
            body["active"] = active
        return await self._http.arequest("PUT", f"/v1/domains/{domain_id}", json=body)

    async def delete(self, domain_id: str) -> APIResponse:
        """Delete a domain (async). See ``DomainsResource.delete()``."""
        return await self._http.arequest("DELETE", f"/v1/domains/{domain_id}")

    async def verify(self, domain_id: str) -> APIResponse:
        """Verify DNS for a domain (async). See ``DomainsResource.verify()``."""
        return await self._http.arequest("POST", f"/v1/domains/{domain_id}/verify")

    async def dns_records(self, domain_id: str) -> APIResponse:
        """Get DNS records for a domain (async). See ``DomainsResource.dns_records()``."""
        return await self._http.arequest("GET", f"/v1/domains/{domain_id}/dns")

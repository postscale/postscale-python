from __future__ import annotations

from typing import Any, Dict, Optional

from .._http import HTTPClient
from ..types import APIResponse


class DKIMResource:
    """Synchronous resource for the DKIM API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def generate(
        self,
        domain_id: str,
        *,
        selector: Optional[str] = None,
    ) -> APIResponse:
        """Generate a new DKIM key for a domain.

        Args:
            domain_id: The domain identifier.
            selector: Optional DKIM selector. If not provided, one will be
                generated automatically.

        Returns:
            APIResponse with the generated DKIM key details.
        """
        body: Dict[str, Any] = {}
        if selector is not None:
            body["selector"] = selector
        return self._http.request("POST", f"/v1/domains/{domain_id}/dkim", json=body)

    def list(self, domain_id: str) -> APIResponse:
        """List all DKIM keys for a domain.

        Args:
            domain_id: The domain identifier.

        Returns:
            APIResponse with the list of DKIM keys.
        """
        return self._http.request("GET", f"/v1/domains/{domain_id}/dkim")

    def rotate(
        self,
        domain_id: str,
        *,
        old_selector: str,
        new_selector: str,
    ) -> APIResponse:
        """Rotate a DKIM key.

        Args:
            domain_id: The domain identifier.
            old_selector: The current DKIM selector to be replaced.
            new_selector: The new DKIM selector.

        Returns:
            APIResponse with the new DKIM key details.
        """
        body: Dict[str, Any] = {
            "old_selector": old_selector,
            "new_selector": new_selector,
        }
        return self._http.request("POST", f"/v1/domains/{domain_id}/dkim/rotate", json=body)

    def deactivate(self, domain_id: str, selector: str) -> APIResponse:
        """Deactivate a DKIM key.

        Args:
            domain_id: The domain identifier.
            selector: The DKIM selector to deactivate.

        Returns:
            APIResponse (empty on success).
        """
        return self._http.request("DELETE", f"/v1/domains/{domain_id}/dkim/{selector}")


class AsyncDKIMResource:
    """Asynchronous resource for the DKIM API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def generate(
        self,
        domain_id: str,
        *,
        selector: Optional[str] = None,
    ) -> APIResponse:
        """Generate a new DKIM key (async). See ``DKIMResource.generate()``."""
        body: Dict[str, Any] = {}
        if selector is not None:
            body["selector"] = selector
        return await self._http.arequest("POST", f"/v1/domains/{domain_id}/dkim", json=body)

    async def list(self, domain_id: str) -> APIResponse:
        """List DKIM keys (async). See ``DKIMResource.list()``."""
        return await self._http.arequest("GET", f"/v1/domains/{domain_id}/dkim")

    async def rotate(
        self,
        domain_id: str,
        *,
        old_selector: str,
        new_selector: str,
    ) -> APIResponse:
        """Rotate a DKIM key (async). See ``DKIMResource.rotate()``."""
        body: Dict[str, Any] = {
            "old_selector": old_selector,
            "new_selector": new_selector,
        }
        return await self._http.arequest(
            "POST", f"/v1/domains/{domain_id}/dkim/rotate", json=body
        )

    async def deactivate(self, domain_id: str, selector: str) -> APIResponse:
        """Deactivate a DKIM key (async). See ``DKIMResource.deactivate()``."""
        return await self._http.arequest("DELETE", f"/v1/domains/{domain_id}/dkim/{selector}")

from __future__ import annotations

from typing import Any, Dict, Optional

from .._http import HTTPClient
from ..types import APIResponse, PaginatedResponse


class TemplatesResource:
    """Synchronous resource for the Templates API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def create(
        self,
        *,
        name: str,
        subject: str,
        html_body: Optional[str] = None,
        text_body: Optional[str] = None,
    ) -> APIResponse:
        """Create a new email template.

        Args:
            name: Template name.
            subject: Template subject line (may contain variables).
            html_body: HTML body content (may contain variables).
            text_body: Plain text body content (may contain variables).

        Returns:
            APIResponse with the created template details.
        """
        body: Dict[str, Any] = {
            "name": name,
            "subject": subject,
        }
        if html_body is not None:
            body["html_body"] = html_body
        if text_body is not None:
            body["text_body"] = text_body
        return self._http.request("POST", "/v1/templates", json=body)

    def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> PaginatedResponse:
        """List templates.

        Args:
            limit: Maximum number of results to return.
            offset: Number of results to skip.

        Returns:
            PaginatedResponse containing the list of templates.
        """
        params: Dict[str, Any] = {"limit": limit, "offset": offset}
        return self._http.request("GET", "/v1/templates", params=params, paginated=True)  # type: ignore[return-value]

    def get(self, template_id: str) -> APIResponse:
        """Get a template by ID.

        Args:
            template_id: The template identifier.

        Returns:
            APIResponse with the template details.
        """
        return self._http.request("GET", f"/v1/templates/{template_id}")

    def update(
        self,
        template_id: str,
        *,
        name: Optional[str] = None,
        subject: Optional[str] = None,
        html_body: Optional[str] = None,
        text_body: Optional[str] = None,
    ) -> APIResponse:
        """Update a template.

        Args:
            template_id: The template identifier.
            name: Updated template name.
            subject: Updated subject line.
            html_body: Updated HTML body.
            text_body: Updated plain text body.

        Returns:
            APIResponse with the updated template details.
        """
        body: Dict[str, Any] = {}
        if name is not None:
            body["name"] = name
        if subject is not None:
            body["subject"] = subject
        if html_body is not None:
            body["html_body"] = html_body
        if text_body is not None:
            body["text_body"] = text_body
        return self._http.request("PATCH", f"/v1/templates/{template_id}", json=body)

    def delete(self, template_id: str) -> APIResponse:
        """Delete a template.

        Args:
            template_id: The template identifier.

        Returns:
            APIResponse (empty on success).
        """
        return self._http.request("DELETE", f"/v1/templates/{template_id}")

    def preview(
        self,
        template_id: str,
        *,
        variables: Dict[str, Any],
    ) -> APIResponse:
        """Preview a template with variable substitution.

        Args:
            template_id: The template identifier.
            variables: Dictionary of variable names to values.

        Returns:
            APIResponse with the rendered template content.
        """
        body: Dict[str, Any] = {"variables": variables}
        return self._http.request("POST", f"/v1/templates/{template_id}/preview", json=body)


class AsyncTemplatesResource:
    """Asynchronous resource for the Templates API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def create(
        self,
        *,
        name: str,
        subject: str,
        html_body: Optional[str] = None,
        text_body: Optional[str] = None,
    ) -> APIResponse:
        """Create a template (async). See ``TemplatesResource.create()``."""
        body: Dict[str, Any] = {
            "name": name,
            "subject": subject,
        }
        if html_body is not None:
            body["html_body"] = html_body
        if text_body is not None:
            body["text_body"] = text_body
        return await self._http.arequest("POST", "/v1/templates", json=body)

    async def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> PaginatedResponse:
        """List templates (async). See ``TemplatesResource.list()``."""
        params: Dict[str, Any] = {"limit": limit, "offset": offset}
        return await self._http.arequest("GET", "/v1/templates", params=params, paginated=True)  # type: ignore[return-value]

    async def get(self, template_id: str) -> APIResponse:
        """Get a template (async). See ``TemplatesResource.get()``."""
        return await self._http.arequest("GET", f"/v1/templates/{template_id}")

    async def update(
        self,
        template_id: str,
        *,
        name: Optional[str] = None,
        subject: Optional[str] = None,
        html_body: Optional[str] = None,
        text_body: Optional[str] = None,
    ) -> APIResponse:
        """Update a template (async). See ``TemplatesResource.update()``."""
        body: Dict[str, Any] = {}
        if name is not None:
            body["name"] = name
        if subject is not None:
            body["subject"] = subject
        if html_body is not None:
            body["html_body"] = html_body
        if text_body is not None:
            body["text_body"] = text_body
        return await self._http.arequest("PATCH", f"/v1/templates/{template_id}", json=body)

    async def delete(self, template_id: str) -> APIResponse:
        """Delete a template (async). See ``TemplatesResource.delete()``."""
        return await self._http.arequest("DELETE", f"/v1/templates/{template_id}")

    async def preview(
        self,
        template_id: str,
        *,
        variables: Dict[str, Any],
    ) -> APIResponse:
        """Preview a template (async). See ``TemplatesResource.preview()``."""
        body: Dict[str, Any] = {"variables": variables}
        return await self._http.arequest(
            "POST", f"/v1/templates/{template_id}/preview", json=body
        )

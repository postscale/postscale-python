from __future__ import annotations

from typing import Any, Dict, List, Optional, Union

from .._http import HTTPClient
from ..types import APIResponse, PaginatedResponse


def _build_send_body(
    from_email: str,
    to: Union[str, List[str]],
    subject: str,
    html: Optional[str] = None,
    text: Optional[str] = None,
    html_body: Optional[str] = None,
    text_body: Optional[str] = None,
    cc: Optional[Union[str, List[str]]] = None,
    bcc: Optional[Union[str, List[str]]] = None,
    headers: Optional[Dict[str, str]] = None,
    tags: Optional[List[str]] = None,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Build the request body for the send email endpoint."""
    # Normalize 'to' to a list
    if isinstance(to, str):
        to_list = [to]
    else:
        to_list = list(to)

    # 'html' is a friendly alias for 'html_body'
    resolved_html = html_body if html_body is not None else html
    resolved_text = text_body if text_body is not None else text

    body: Dict[str, Any] = {
        "from": from_email,
        "to": to_list,
        "subject": subject,
    }

    if resolved_html is not None:
        body["html_body"] = resolved_html
    if resolved_text is not None:
        body["text_body"] = resolved_text
    if cc is not None:
        body["cc"] = [cc] if isinstance(cc, str) else list(cc)
    if bcc is not None:
        body["bcc"] = [bcc] if isinstance(bcc, str) else list(bcc)
    if headers is not None:
        body["headers"] = headers
    if tags is not None:
        body["tags"] = tags
    if metadata is not None:
        body["metadata"] = metadata

    return body


class EmailsResource:
    """Synchronous resource for the Emails API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def send(
        self,
        *,
        from_email: str,
        to: Union[str, List[str]],
        subject: str,
        html: Optional[str] = None,
        text: Optional[str] = None,
        html_body: Optional[str] = None,
        text_body: Optional[str] = None,
        cc: Optional[Union[str, List[str]]] = None,
        bcc: Optional[Union[str, List[str]]] = None,
        headers: Optional[Dict[str, str]] = None,
        tags: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> APIResponse:
        """Send a single email.

        Args:
            from_email: Sender email address. Named ``from_email`` because
                ``from`` is a Python reserved word.
            to: Recipient email address or list of addresses.
            subject: Email subject line.
            html: HTML body content (friendly alias for ``html_body``).
            text: Plain text body content (friendly alias for ``text_body``).
            html_body: HTML body content (API name).
            text_body: Plain text body content (API name).
            cc: CC recipients.
            bcc: BCC recipients.
            headers: Additional email headers.
            tags: Tags for categorizing the email.
            metadata: Arbitrary metadata key-value pairs.

        Returns:
            APIResponse with ``message_id``, ``status``, ``warming_phase``,
            ``remaining_today``, and ``remaining_this_hour``.
        """
        body = _build_send_body(
            from_email=from_email,
            to=to,
            subject=subject,
            html=html,
            text=text,
            html_body=html_body,
            text_body=text_body,
            cc=cc,
            bcc=bcc,
            headers=headers,
            tags=tags,
            metadata=metadata,
        )
        return self._http.request("POST", "/v1/emails/send", json=body)

    def batch(
        self,
        emails: List[Dict[str, Any]],
    ) -> APIResponse:
        """Send a batch of emails (max 100).

        Each item in ``emails`` should be a dictionary with the same keys as
        the ``send()`` method (using ``from`` instead of ``from_email`` for the
        sender address, or you can use ``from_email`` and it will be mapped).

        Args:
            emails: List of email request dictionaries.

        Returns:
            APIResponse with ``queued``, ``failed``, ``results``,
            ``warming_phase``, ``remaining_today``, ``remaining_this_hour``.
        """
        # Normalize: if any dict uses 'from_email', map to 'from'
        normalized: List[Dict[str, Any]] = []
        for email in emails:
            e = dict(email)
            if "from_email" in e and "from" not in e:
                e["from"] = e.pop("from_email")
            # Normalize 'to' to a list
            if isinstance(e.get("to"), str):
                e["to"] = [e["to"]]
            # Map friendly aliases
            if "html" in e and "html_body" not in e:
                e["html_body"] = e.pop("html")
            if "text" in e and "text_body" not in e:
                e["text_body"] = e.pop("text")
            normalized.append(e)

        return self._http.request("POST", "/v1/emails/batch", json={"emails": normalized})

    def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        from_address: Optional[str] = None,
        to: Optional[str] = None,
        status: Optional[str] = None,
        tag: Optional[str] = None,
        from_date: Optional[str] = None,
        to_date: Optional[str] = None,
    ) -> PaginatedResponse:
        """List emails with optional filters.

        Args:
            limit: Maximum number of results to return.
            offset: Number of results to skip.
            from_address: Filter by sender address.
            to: Filter by recipient address.
            status: Filter by email status.
            tag: Filter by tag.
            from_date: Filter by start date (ISO 8601).
            to_date: Filter by end date (ISO 8601).

        Returns:
            PaginatedResponse containing the list of emails.
        """
        params: Dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "from": from_address,
            "to": to,
            "status": status,
            "tag": tag,
            "from_date": from_date,
            "to_date": to_date,
        }
        return self._http.request("GET", "/v1/emails", params=params, paginated=True)  # type: ignore[return-value]

    def get(self, email_id: str) -> APIResponse:
        """Get a single email by ID.

        Args:
            email_id: The email identifier.

        Returns:
            APIResponse with the email details.
        """
        return self._http.request("GET", f"/v1/emails/{email_id}")

    def events(self, email_id: str) -> APIResponse:
        """Get delivery events for an email.

        Args:
            email_id: The email identifier.

        Returns:
            APIResponse with the list of delivery events.
        """
        return self._http.request("GET", f"/v1/emails/{email_id}/events")


class AsyncEmailsResource:
    """Asynchronous resource for the Emails API."""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def send(
        self,
        *,
        from_email: str,
        to: Union[str, List[str]],
        subject: str,
        html: Optional[str] = None,
        text: Optional[str] = None,
        html_body: Optional[str] = None,
        text_body: Optional[str] = None,
        cc: Optional[Union[str, List[str]]] = None,
        bcc: Optional[Union[str, List[str]]] = None,
        headers: Optional[Dict[str, str]] = None,
        tags: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> APIResponse:
        """Send a single email (async).

        See ``EmailsResource.send()`` for parameter documentation.
        """
        body = _build_send_body(
            from_email=from_email,
            to=to,
            subject=subject,
            html=html,
            text=text,
            html_body=html_body,
            text_body=text_body,
            cc=cc,
            bcc=bcc,
            headers=headers,
            tags=tags,
            metadata=metadata,
        )
        return await self._http.arequest("POST", "/v1/emails/send", json=body)

    async def batch(
        self,
        emails: List[Dict[str, Any]],
    ) -> APIResponse:
        """Send a batch of emails (async). See ``EmailsResource.batch()``."""
        normalized: List[Dict[str, Any]] = []
        for email in emails:
            e = dict(email)
            if "from_email" in e and "from" not in e:
                e["from"] = e.pop("from_email")
            if isinstance(e.get("to"), str):
                e["to"] = [e["to"]]
            if "html" in e and "html_body" not in e:
                e["html_body"] = e.pop("html")
            if "text" in e and "text_body" not in e:
                e["text_body"] = e.pop("text")
            normalized.append(e)

        return await self._http.arequest("POST", "/v1/emails/batch", json={"emails": normalized})

    async def list(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        from_address: Optional[str] = None,
        to: Optional[str] = None,
        status: Optional[str] = None,
        tag: Optional[str] = None,
        from_date: Optional[str] = None,
        to_date: Optional[str] = None,
    ) -> PaginatedResponse:
        """List emails (async). See ``EmailsResource.list()``."""
        params: Dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "from": from_address,
            "to": to,
            "status": status,
            "tag": tag,
            "from_date": from_date,
            "to_date": to_date,
        }
        return await self._http.arequest("GET", "/v1/emails", params=params, paginated=True)  # type: ignore[return-value]

    async def get(self, email_id: str) -> APIResponse:
        """Get a single email by ID (async). See ``EmailsResource.get()``."""
        return await self._http.arequest("GET", f"/v1/emails/{email_id}")

    async def events(self, email_id: str) -> APIResponse:
        """Get delivery events for an email (async). See ``EmailsResource.events()``."""
        return await self._http.arequest("GET", f"/v1/emails/{email_id}/events")

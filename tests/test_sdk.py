from __future__ import annotations

import json

import httpx
import pytest

import postscale._http as http_module
from postscale import (
    Postscale,
    PostscaleValidationError,
    attachment_from_bytes,
    sign_webhook_body,
    verify_webhook_signature,
)


def make_client(handler, *, max_retries: int = 3) -> Postscale:
    transport = httpx.MockTransport(handler)
    return Postscale(
        "ps_test_key",
        base_url="https://api.test",
        client=httpx.Client(transport=transport),
        max_retries=max_retries,
    )


def test_send_uses_public_endpoint_and_api_native_fields() -> None:
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(
            202,
            json={"message_id": "msg_123", "status": "queued"},
            headers={"X-Request-ID": "req_123"},
        )

    client = make_client(handler)
    result = client.emails.send(
        {
            "from": "hello@example.com",
            "to": ["user@example.com"],
            "subject": "Hello",
            "html_body": "<p>Hello</p>",
        }
    )

    assert result.error is None
    assert result.data == {"message_id": "msg_123", "status": "queued"}
    assert result.headers.request_id == "req_123"
    assert requests[0].method == "POST"
    assert requests[0].url.path == "/v1/send"
    assert json.loads(requests[0].content) == {
        "from": "hello@example.com",
        "to": ["user@example.com"],
        "subject": "Hello",
        "html_body": "<p>Hello</p>",
    }


def test_send_does_not_retry_non_idempotent_mutation() -> None:
    calls = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        return httpx.Response(500, json={"error": "internal_error", "message": "temporary"})

    client = make_client(handler, max_retries=3)
    result = client.emails.send(
        {
            "from": "hello@example.com",
            "to": ["user@example.com"],
            "subject": "Hello",
            "text_body": "Hello",
        }
    )

    assert calls == 1
    assert result.data is None
    assert result.error is not None
    assert result.error.code == "internal_error"


def test_get_retries_idempotent_requests(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(http_module.time, "sleep", lambda _: None)
    calls = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        if calls == 1:
            return httpx.Response(500, json={"error": "internal_error"})
        return httpx.Response(200, json={"domains": []})

    client = make_client(handler, max_retries=1)
    result = client.domains.list({"limit": 10})

    assert calls == 2
    assert result.error is None
    assert result.data == {"domains": []}


def test_errors_expose_request_id_and_simple_envelope() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            400,
            json={"error": "bad_request", "message": "from is required"},
            headers={"X-Request-ID": "req_123"},
        )

    client = make_client(handler)
    result = client.emails.send({"from": "", "to": ["user@example.com"]})

    assert result.data is None
    assert result.error is not None
    assert result.error.code == "bad_request"
    assert result.error.message == "from is required"
    assert result.error.request_id == "req_123"
    assert result.headers.request_id == "req_123"


def test_attachment_helper_and_limits() -> None:
    attachment = attachment_from_bytes("hello.txt", b"hello", "text/plain")

    assert attachment == {
        "filename": "hello.txt",
        "content": "aGVsbG8=",
        "content_type": "text/plain",
    }

    with pytest.raises(PostscaleValidationError):
        Postscale("ps_test_key").emails.send(
            {
                "from": "hello@example.com",
                "to": ["user@example.com"],
                "attachments": [attachment] * 11,
            }
        )


def test_webhook_verification_supports_rotation() -> None:
    body = b'{"type":"email.received"}'
    header = sign_webhook_body(body, "new_secret", timestamp=1_700_000_000)
    header = f"{header},v1={'0' * 64}"

    result = verify_webhook_signature(
        body,
        header,
        ["old_secret", "new_secret"],
        now=1_700_000_010,
    )

    assert result.valid is True
    assert result.timestamp == 1_700_000_000


def test_api_keys_resource_is_not_exported() -> None:
    client = Postscale("ps_test_key")

    assert not hasattr(client, "api_keys")


def test_inbound_attachment_download_returns_bytes() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/v1/inbound-emails/email_123/attachments/att_123/download"
        return httpx.Response(200, content=b"file-bytes")

    client = make_client(handler)
    result = client.inbound.download_attachment("email_123", "att_123")

    assert result.error is None
    assert result.data == b"file-bytes"

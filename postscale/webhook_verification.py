from __future__ import annotations

import hashlib
import hmac
import time
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal

WebhookVerificationErrorCode = Literal[
    "missing_secret",
    "malformed_header",
    "missing_timestamp",
    "missing_signature",
    "timestamp_outside_tolerance",
    "signature_mismatch",
]


@dataclass(frozen=True)
class WebhookVerificationResult:
    valid: bool
    code: WebhookVerificationErrorCode | None = None
    message: str | None = None
    timestamp: int | None = None


def verify_webhook_signature(
    body: str | bytes | bytearray | memoryview,
    header: str | None,
    secrets: str | Sequence[str],
    *,
    now: int | None = None,
    tolerance_seconds: int = 300,
) -> WebhookVerificationResult:
    secret_values = [secrets] if isinstance(secrets, str) else secrets
    candidates = [secret for secret in secret_values if secret]
    if not candidates:
        return _invalid("missing_secret", "At least one webhook secret is required.")

    parsed = _parse_header(header)
    if isinstance(parsed, WebhookVerificationResult):
        return parsed

    timestamp, signatures = parsed
    current = int(time.time()) if now is None else now
    if abs(current - timestamp) > tolerance_seconds:
        return _invalid(
            "timestamp_outside_tolerance",
            "Webhook signature timestamp is outside the allowed tolerance.",
            timestamp,
        )

    body_bytes = body.encode("utf-8") if isinstance(body, str) else bytes(body)
    signed_payload = f"{timestamp}.".encode() + body_bytes

    for secret in candidates:
        expected = hmac.new(secret.encode("utf-8"), signed_payload, hashlib.sha256).hexdigest()
        for signature in signatures:
            if hmac.compare_digest(expected, signature):
                return WebhookVerificationResult(valid=True, timestamp=timestamp)

    return _invalid("signature_mismatch", "Webhook signature does not match.", timestamp)


def sign_webhook_body(
    body: str | bytes | bytearray | memoryview,
    secret: str,
    timestamp: int | None = None,
) -> str:
    seconds = int(time.time()) if timestamp is None else timestamp
    body_bytes = body.encode("utf-8") if isinstance(body, str) else bytes(body)
    signature = hmac.new(
        secret.encode("utf-8"),
        f"{seconds}.".encode() + body_bytes,
        hashlib.sha256,
    ).hexdigest()
    return f"t={seconds},v1={signature}"


def _parse_header(header: str | None) -> tuple[int, list[str]] | WebhookVerificationResult:
    if header is None or not header.strip():
        return _invalid("malformed_header", "Webhook signature header is empty.")

    timestamp_raw: str | None = None
    signatures: list[str] = []

    for part in header.split(","):
        key, separator, value = part.strip().partition("=")
        if not key or separator != "=" or not value:
            return _invalid("malformed_header", "Webhook signature header is malformed.")
        if key == "t":
            if timestamp_raw is not None:
                return _invalid(
                    "malformed_header",
                    "Webhook signature header has multiple timestamps.",
                )
            timestamp_raw = value
        elif key == "v1":
            signatures.append(value)

    if timestamp_raw is None:
        return _invalid("missing_timestamp", "Webhook signature header is missing t=.")
    if not signatures:
        return _invalid("missing_signature", "Webhook signature header is missing v1=.")

    try:
        timestamp = int(timestamp_raw)
    except ValueError:
        return _invalid("malformed_header", "Webhook signature timestamp is malformed.")

    return timestamp, signatures


def _invalid(
    code: WebhookVerificationErrorCode,
    message: str,
    timestamp: int | None = None,
) -> WebhookVerificationResult:
    return WebhookVerificationResult(valid=False, code=code, message=message, timestamp=timestamp)

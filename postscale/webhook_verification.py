from __future__ import annotations

import hashlib
import hmac
import time
from typing import Optional, Union

from .errors import PostscaleError


class WebhookVerificationError(PostscaleError):
    """Raised when webhook signature verification fails."""

    def __init__(self, message: str = "Webhook signature verification failed") -> None:
        super().__init__(message)


def verify_signature(
    body: Union[str, bytes],
    signature: str,
    secret: str,
    *,
    tolerance: Optional[int] = 300,
) -> bool:
    """Verify a Postscale webhook signature.

    Computes an HMAC-SHA256 of the raw request body using the webhook secret
    and compares it to the provided signature. Optionally validates that the
    timestamp in the signature is within the tolerance window.

    The expected signature format is ``t=<unix_timestamp>,v1=<hex_digest>``.
    If the signature is a plain hex digest (no ``t=`` prefix), timestamp
    validation is skipped.

    Args:
        body: The raw request body (string or bytes).
        signature: The signature from the ``X-Postscale-Signature`` header.
        secret: The webhook secret key.
        tolerance: Maximum age of the webhook in seconds. Set to ``None``
            to disable timestamp checking. Defaults to 300 (5 minutes).

    Returns:
        ``True`` if the signature is valid.

    Raises:
        WebhookVerificationError: If the signature is invalid or the
            timestamp is outside the tolerance window.
    """
    if isinstance(body, str):
        body_bytes = body.encode("utf-8")
    else:
        body_bytes = body

    secret_bytes = secret.encode("utf-8")

    # Parse signature: could be "t=<ts>,v1=<hex>" or just a hex digest
    timestamp: Optional[int] = None
    sig_hex: Optional[str] = None

    if signature.startswith("t="):
        parts = {}
        for part in signature.split(","):
            key_val = part.split("=", 1)
            if len(key_val) == 2:
                parts[key_val[0].strip()] = key_val[1].strip()

        ts_str = parts.get("t")
        sig_hex = parts.get("v1")

        if ts_str is not None:
            try:
                timestamp = int(ts_str)
            except ValueError:
                raise WebhookVerificationError("Invalid timestamp in signature")

        if sig_hex is None:
            raise WebhookVerificationError("Missing v1 component in signature")

        # Check timestamp tolerance
        if tolerance is not None and timestamp is not None:
            now = int(time.time())
            if abs(now - timestamp) > tolerance:
                raise WebhookVerificationError(
                    f"Webhook timestamp is outside the tolerance of {tolerance} seconds"
                )

        # Compute expected signature: HMAC-SHA256 of "<timestamp>.<body>"
        signed_payload = f"{timestamp}.".encode("utf-8") + body_bytes
        expected = hmac.new(secret_bytes, signed_payload, hashlib.sha256).hexdigest()
    else:
        # Plain hex signature (no timestamp)
        sig_hex = signature.strip()
        expected = hmac.new(secret_bytes, body_bytes, hashlib.sha256).hexdigest()

    if not hmac.compare_digest(expected, sig_hex):
        raise WebhookVerificationError("Webhook signature does not match")

    return True

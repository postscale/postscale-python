"""Official Python SDK for the Postscale email API."""

from __future__ import annotations

from .attachments import attachment_from_bytes, attachment_from_file
from .client import AsyncPostscale, Postscale
from .errors import PostscaleConfigurationError, PostscaleError, PostscaleValidationError
from .types import PostscaleAPIError, PostscaleHeaders, PostscaleResult
from .webhook_verification import (
    WebhookVerificationResult,
    sign_webhook_body,
    verify_webhook_signature,
)

__all__ = [
    "AsyncPostscale",
    "Postscale",
    "PostscaleAPIError",
    "PostscaleConfigurationError",
    "PostscaleError",
    "PostscaleHeaders",
    "PostscaleResult",
    "PostscaleValidationError",
    "WebhookVerificationResult",
    "attachment_from_bytes",
    "attachment_from_file",
    "sign_webhook_body",
    "verify_webhook_signature",
]

__version__ = "1.0.0"

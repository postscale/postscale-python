"""Postscale Python SDK - Official client library for the Postscale email API."""

from __future__ import annotations

from .client import AsyncPostscale, Postscale
from .errors import (
    APIError,
    AuthenticationError,
    InternalServerError,
    NotFoundError,
    PostscaleError,
    RateLimitError,
    ValidationError,
)
from .types import APIResponse, PaginatedResponse
from .webhook_verification import WebhookVerificationError, verify_signature

__all__ = [
    # Clients
    "Postscale",
    "AsyncPostscale",
    # Response types
    "APIResponse",
    "PaginatedResponse",
    # Errors
    "PostscaleError",
    "APIError",
    "AuthenticationError",
    "RateLimitError",
    "NotFoundError",
    "ValidationError",
    "InternalServerError",
    "WebhookVerificationError",
    # Utilities
    "verify_signature",
]

__version__ = "0.1.0"

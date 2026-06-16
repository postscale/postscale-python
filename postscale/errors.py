from __future__ import annotations


class PostscaleError(Exception):
    """Base class for local SDK errors."""


class PostscaleConfigurationError(PostscaleError):
    """Raised when the SDK cannot be configured locally."""


class PostscaleValidationError(PostscaleError):
    """Raised when a local helper receives invalid input."""

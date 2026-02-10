from __future__ import annotations

from typing import Any, Dict, Optional


class PostscaleError(Exception):
    """Base exception for all Postscale SDK errors."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(message={self.message!r})"


class APIError(PostscaleError):
    """Raised when the Postscale API returns an error response."""

    def __init__(
        self,
        message: str,
        status_code: int,
        code: Optional[str] = None,
        body: Optional[Dict[str, Any]] = None,
    ) -> None:
        self.status_code = status_code
        self.code = code
        self.body = body or {}
        super().__init__(message)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"status_code={self.status_code}, "
            f"code={self.code!r}, "
            f"message={self.message!r})"
        )


class AuthenticationError(APIError):
    """Raised when the API key is invalid or missing (HTTP 401)."""

    def __init__(
        self,
        message: str = "Invalid or missing API key",
        body: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message=message, status_code=401, code="authentication_error", body=body)


class RateLimitError(APIError):
    """Raised when a rate limit is exceeded (HTTP 429)."""

    def __init__(
        self,
        message: str,
        limit_type: Optional[str] = None,
        limit: Optional[int] = None,
        used: Optional[int] = None,
        retry_after_seconds: Optional[int] = None,
        warming_phase: Optional[str] = None,
        body: Optional[Dict[str, Any]] = None,
    ) -> None:
        self.limit_type = limit_type
        self.limit = limit
        self.used = used
        self.retry_after_seconds = retry_after_seconds
        self.warming_phase = warming_phase
        super().__init__(message=message, status_code=429, code="rate_limit_exceeded", body=body)

    def __repr__(self) -> str:
        return (
            f"RateLimitError("
            f"limit_type={self.limit_type!r}, "
            f"limit={self.limit}, "
            f"used={self.used}, "
            f"retry_after_seconds={self.retry_after_seconds}, "
            f"message={self.message!r})"
        )


class NotFoundError(APIError):
    """Raised when a resource is not found (HTTP 404)."""

    def __init__(
        self,
        message: str = "Resource not found",
        body: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message=message, status_code=404, code="not_found", body=body)


class ValidationError(APIError):
    """Raised when the request body fails validation (HTTP 400/422)."""

    def __init__(
        self,
        message: str,
        status_code: int = 400,
        body: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(
            message=message, status_code=status_code, code="validation_error", body=body
        )


class InternalServerError(APIError):
    """Raised when the server returns a 5xx error after all retries are exhausted."""

    def __init__(
        self,
        message: str = "Internal server error",
        status_code: int = 500,
        body: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(
            message=message, status_code=status_code, code="internal_server_error", body=body
        )

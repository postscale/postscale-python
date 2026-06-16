from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Generic, TypeVar

import httpx

T = TypeVar("T")


@dataclass(frozen=True)
class PostscaleHeaders:
    headers: httpx.Headers
    request_id: str | None = None
    retry_after: str | None = None


@dataclass(frozen=True)
class PostscaleAPIError(Exception):
    message: str
    code: str = "api_error"
    status_code: int | None = None
    request_id: str | None = None
    body: Any = None

    def __str__(self) -> str:
        return self.message


@dataclass(frozen=True)
class PostscaleResult(Generic[T]):
    data: T | None
    error: PostscaleAPIError | None
    headers: PostscaleHeaders


JSONMapping = Mapping[str, Any]
JSONValue = Any

from __future__ import annotations

from collections.abc import Mapping
from typing import Any
from urllib.parse import quote

from .._http import ParseAs, PostscaleHttpClient
from ..types import PostscaleResult


def encode_path(value: str) -> str:
    return quote(value, safe="")


class SyncResource:
    def __init__(self, http: PostscaleHttpClient) -> None:
        self._http = http

    def _request(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        params: Mapping[str, Any] | None = None,
        parse_as: ParseAs = "json",
    ) -> PostscaleResult[Any]:
        return self._http.request(method, path, json=json, params=params, parse_as=parse_as)


class AsyncResource:
    def __init__(self, http: PostscaleHttpClient) -> None:
        self._http = http

    async def _request(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        params: Mapping[str, Any] | None = None,
        parse_as: ParseAs = "json",
    ) -> PostscaleResult[Any]:
        return await self._http.arequest(
            method,
            path,
            json=json,
            params=params,
            parse_as=parse_as,
        )

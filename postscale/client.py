from __future__ import annotations

from collections.abc import Mapping

import httpx

from ._http import DEFAULT_MAX_RETRIES, DEFAULT_TIMEOUT, PostscaleHttpClient
from .resources import (
    AliasesResource,
    AsyncAliasesResource,
    AsyncDKIMResource,
    AsyncDomainsResource,
    AsyncEmailsResource,
    AsyncInboundResource,
    AsyncStatsResource,
    AsyncSuppressionsResource,
    AsyncTemplatesResource,
    AsyncTrustResource,
    AsyncUsageResource,
    AsyncWarmingResource,
    AsyncWebhooksResource,
    DKIMResource,
    DomainsResource,
    EmailsResource,
    InboundResource,
    StatsResource,
    SuppressionsResource,
    TemplatesResource,
    TrustResource,
    UsageResource,
    WarmingResource,
    WebhooksResource,
)


class Postscale:
    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        headers: Mapping[str, str] | None = None,
        client: httpx.Client | None = None,
    ) -> None:
        self._http = PostscaleHttpClient(
            api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            headers=headers,
            client=client,
        )

        self.emails = EmailsResource(self._http)
        self.domains = DomainsResource(self._http)
        self.dkim = DKIMResource(self._http)
        self.aliases = AliasesResource(self._http)
        self.inbound = InboundResource(self._http)
        self.stats = StatsResource(self._http)
        self.warming = WarmingResource(self._http)
        self.suppressions = SuppressionsResource(self._http)
        self.webhooks = WebhooksResource(self._http)
        self.templates = TemplatesResource(self._http)
        self.usage = UsageResource(self._http)
        self.trust = TrustResource(self._http)

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> Postscale:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


class AsyncPostscale:
    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        headers: Mapping[str, str] | None = None,
        client: httpx.AsyncClient | None = None,
    ) -> None:
        self._http = PostscaleHttpClient(
            api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            headers=headers,
            async_client=client,
        )

        self.emails = AsyncEmailsResource(self._http)
        self.domains = AsyncDomainsResource(self._http)
        self.dkim = AsyncDKIMResource(self._http)
        self.aliases = AsyncAliasesResource(self._http)
        self.inbound = AsyncInboundResource(self._http)
        self.stats = AsyncStatsResource(self._http)
        self.warming = AsyncWarmingResource(self._http)
        self.suppressions = AsyncSuppressionsResource(self._http)
        self.webhooks = AsyncWebhooksResource(self._http)
        self.templates = AsyncTemplatesResource(self._http)
        self.usage = AsyncUsageResource(self._http)
        self.trust = AsyncTrustResource(self._http)

    async def close(self) -> None:
        await self._http.aclose()

    async def __aenter__(self) -> AsyncPostscale:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()

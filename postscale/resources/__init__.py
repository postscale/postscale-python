from __future__ import annotations

from .aliases import AliasesResource, AsyncAliasesResource
from .dkim import AsyncDKIMResource, DKIMResource
from .domains import AsyncDomainsResource, DomainsResource
from .emails import AsyncEmailsResource, EmailsResource
from .inbound import AsyncInboundResource, InboundResource
from .stats import AsyncStatsResource, StatsResource
from .suppressions import AsyncSuppressionsResource, SuppressionsResource
from .templates import AsyncTemplatesResource, TemplatesResource
from .trust import AsyncTrustResource, TrustResource
from .usage import AsyncUsageResource, UsageResource
from .warming import AsyncWarmingResource, WarmingResource
from .webhooks import AsyncWebhooksResource, WebhooksResource

__all__ = [
    "AliasesResource",
    "AsyncAliasesResource",
    "AsyncDKIMResource",
    "AsyncDomainsResource",
    "AsyncEmailsResource",
    "AsyncInboundResource",
    "AsyncStatsResource",
    "AsyncSuppressionsResource",
    "AsyncTemplatesResource",
    "AsyncTrustResource",
    "AsyncUsageResource",
    "AsyncWarmingResource",
    "AsyncWebhooksResource",
    "DKIMResource",
    "DomainsResource",
    "EmailsResource",
    "InboundResource",
    "StatsResource",
    "SuppressionsResource",
    "TemplatesResource",
    "TrustResource",
    "UsageResource",
    "WarmingResource",
    "WebhooksResource",
]

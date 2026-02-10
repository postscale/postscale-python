from __future__ import annotations

from .aliases import AliasesResource, AsyncAliasesResource
from .api_keys import APIKeysResource, AsyncAPIKeysResource
from .dkim import DKIMResource, AsyncDKIMResource
from .domains import DomainsResource, AsyncDomainsResource
from .emails import EmailsResource, AsyncEmailsResource
from .inbound import InboundResource, AsyncInboundResource
from .stats import StatsResource, AsyncStatsResource
from .suppressions import SuppressionsResource, AsyncSuppressionsResource
from .templates import TemplatesResource, AsyncTemplatesResource
from .warming import WarmingResource, AsyncWarmingResource
from .webhooks import WebhooksResource, AsyncWebhooksResource

__all__ = [
    "AliasesResource",
    "AsyncAliasesResource",
    "APIKeysResource",
    "AsyncAPIKeysResource",
    "DKIMResource",
    "AsyncDKIMResource",
    "DomainsResource",
    "AsyncDomainsResource",
    "EmailsResource",
    "AsyncEmailsResource",
    "InboundResource",
    "AsyncInboundResource",
    "StatsResource",
    "AsyncStatsResource",
    "SuppressionsResource",
    "AsyncSuppressionsResource",
    "TemplatesResource",
    "AsyncTemplatesResource",
    "WarmingResource",
    "AsyncWarmingResource",
    "WebhooksResource",
    "AsyncWebhooksResource",
]

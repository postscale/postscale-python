from __future__ import annotations

import os
from typing import Optional, Union

from ._http import DEFAULT_BASE_URL, DEFAULT_RETRIES, DEFAULT_TIMEOUT, HTTPClient
from .errors import PostscaleError
from .resources.aliases import AliasesResource, AsyncAliasesResource
from .resources.api_keys import APIKeysResource, AsyncAPIKeysResource
from .resources.dkim import DKIMResource, AsyncDKIMResource
from .resources.domains import DomainsResource, AsyncDomainsResource
from .resources.emails import EmailsResource, AsyncEmailsResource
from .resources.inbound import InboundResource, AsyncInboundResource
from .resources.stats import StatsResource, AsyncStatsResource
from .resources.suppressions import SuppressionsResource, AsyncSuppressionsResource
from .resources.templates import TemplatesResource, AsyncTemplatesResource
from .resources.warming import WarmingResource, AsyncWarmingResource
from .resources.webhooks import WebhooksResource, AsyncWebhooksResource
from .webhook_verification import verify_signature


class _WebhookNamespace:
    """Static namespace that allows ``Postscale.webhooks.verify(...)`` as a class-level call.

    When accessed on the class itself (not an instance), this provides the static
    ``verify`` method. On instances, ``webhooks`` resolves to the ``WebhooksResource``
    for making API calls, which also has a static ``verify`` method.
    """

    @staticmethod
    def verify(
        body: Union[str, bytes],
        signature: str,
        secret: str,
        *,
        tolerance: Optional[int] = 300,
    ) -> bool:
        """Verify a Postscale webhook signature.

        Args:
            body: Raw request body (string or bytes).
            signature: Value of the ``X-Postscale-Signature`` header.
            secret: The webhook secret key.
            tolerance: Maximum age in seconds (default 300). Pass ``None``
                to disable timestamp checking.

        Returns:
            ``True`` if the signature is valid.

        Raises:
            WebhookVerificationError: If verification fails.
        """
        return verify_signature(body, signature, secret, tolerance=tolerance)


class Postscale:
    """Synchronous Postscale API client.

    Usage::

        from postscale import Postscale

        client = Postscale(api_key="ps_live_your_api_key")
        result = client.emails.send(
            from_email="hello@yourapp.com",
            to="user@example.com",
            subject="Welcome!",
            html="<h1>Hello World</h1>",
        )
        print(result.message_id)

    The client exposes resource objects for each API area:

    - ``client.emails`` -- send and manage emails
    - ``client.domains`` -- manage sending domains
    - ``client.dkim`` -- manage DKIM keys
    - ``client.aliases`` -- manage email aliases
    - ``client.inbound`` -- view inbound emails
    - ``client.stats`` -- domain statistics
    - ``client.warming`` -- IP warming management
    - ``client.suppressions`` -- suppression list management
    - ``client.webhooks`` -- webhook management and signature verification
    - ``client.templates`` -- email template management
    - ``client.api_keys`` -- API key management

    Webhook verification is also available as a static method::

        Postscale.webhooks.verify(body, signature, secret)
    """

    # Class-level webhook namespace for static verification
    webhooks: Union[WebhooksResource, _WebhookNamespace] = _WebhookNamespace()

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: Union[int, float] = DEFAULT_TIMEOUT,
        retries: int = DEFAULT_RETRIES,
        debug: bool = False,
    ) -> None:
        """Initialize the Postscale client.

        Args:
            api_key: Your Postscale API key. If not provided, reads from the
                ``POSTSCALE_API_KEY`` environment variable.
            base_url: Base URL for the API. Defaults to
                ``https://api.postscale.io``.
            timeout: Request timeout in seconds (or milliseconds if > 1000).
                Defaults to 30 seconds.
            retries: Number of retry attempts for failed requests.
                Defaults to 3.
            debug: Enable debug logging. Defaults to ``False``.

        Raises:
            PostscaleError: If no API key is provided or found.
        """
        resolved_key = api_key or os.environ.get("POSTSCALE_API_KEY")
        if not resolved_key:
            raise PostscaleError(
                "No API key provided. Pass api_key= or set the POSTSCALE_API_KEY "
                "environment variable."
            )

        self._http = HTTPClient(
            api_key=resolved_key,
            base_url=base_url,
            timeout=timeout,
            retries=retries,
            debug=debug,
        )

        # Initialize all resource instances
        self.emails = EmailsResource(self._http)
        self.domains = DomainsResource(self._http)
        self.dkim = DKIMResource(self._http)
        self.aliases = AliasesResource(self._http)
        self.inbound = InboundResource(self._http)
        self.stats = StatsResource(self._http)
        self.warming = WarmingResource(self._http)
        self.suppressions = SuppressionsResource(self._http)
        self.webhooks = WebhooksResource(self._http)  # type: ignore[assignment]
        self.templates = TemplatesResource(self._http)
        self.api_keys = APIKeysResource(self._http)

    def close(self) -> None:
        """Close the underlying HTTP client and release resources."""
        self._http.close()

    def __enter__(self) -> Postscale:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    def __repr__(self) -> str:
        return f"Postscale(base_url={self._http.base_url!r})"


class AsyncPostscale:
    """Asynchronous Postscale API client.

    Usage::

        import asyncio
        from postscale import AsyncPostscale

        async def main():
            client = AsyncPostscale(api_key="ps_live_your_api_key")
            result = await client.emails.send(
                from_email="hello@yourapp.com",
                to="user@example.com",
                subject="Welcome!",
                html="<h1>Hello World</h1>",
            )
            print(result.message_id)
            await client.close()

        asyncio.run(main())

    Supports async context manager::

        async with AsyncPostscale(api_key="ps_live_...") as client:
            result = await client.emails.send(...)
    """

    # Class-level webhook namespace for static verification
    webhooks: Union[AsyncWebhooksResource, _WebhookNamespace] = _WebhookNamespace()

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        timeout: Union[int, float] = DEFAULT_TIMEOUT,
        retries: int = DEFAULT_RETRIES,
        debug: bool = False,
    ) -> None:
        """Initialize the async Postscale client.

        See ``Postscale.__init__()`` for parameter documentation.
        """
        resolved_key = api_key or os.environ.get("POSTSCALE_API_KEY")
        if not resolved_key:
            raise PostscaleError(
                "No API key provided. Pass api_key= or set the POSTSCALE_API_KEY "
                "environment variable."
            )

        self._http = HTTPClient(
            api_key=resolved_key,
            base_url=base_url,
            timeout=timeout,
            retries=retries,
            debug=debug,
        )

        self.emails = AsyncEmailsResource(self._http)
        self.domains = AsyncDomainsResource(self._http)
        self.dkim = AsyncDKIMResource(self._http)
        self.aliases = AsyncAliasesResource(self._http)
        self.inbound = AsyncInboundResource(self._http)
        self.stats = AsyncStatsResource(self._http)
        self.warming = AsyncWarmingResource(self._http)
        self.suppressions = AsyncSuppressionsResource(self._http)
        self.webhooks = AsyncWebhooksResource(self._http)  # type: ignore[assignment]
        self.templates = AsyncTemplatesResource(self._http)
        self.api_keys = AsyncAPIKeysResource(self._http)

    async def close(self) -> None:
        """Close the underlying async HTTP client and release resources."""
        await self._http.aclose()

    async def __aenter__(self) -> AsyncPostscale:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()

    def __repr__(self) -> str:
        return f"AsyncPostscale(base_url={self._http.base_url!r})"

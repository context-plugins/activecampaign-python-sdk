from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.accounts import AsyncAccounts
from .apis.addresses import AsyncAddresses
from .apis.ai import AsyncAi
from .apis.ai_customization_documents import AsyncAiCustomizationDocuments
from .apis.ai_customization_instructions import AsyncAiCustomizationInstructions
from .apis.ai_customization_profiles import AsyncAiCustomizationProfiles
from .apis.automations import AsyncAutomations
from .apis.branding_api import AsyncBrandingApi
from .apis.broadcasts import AsyncBroadcasts
from .apis.bulk_import import AsyncBulkImport
from .apis.calendars import AsyncCalendars
from .apis.campaigns import AsyncCampaigns
from .apis.child_account_snapshots import AsyncChildAccountSnapshots
from .apis.child_accounts import AsyncChildAccounts
from .apis.contacts import AsyncContacts
from .apis.conversations import AsyncConversations
from .apis.count_history import AsyncCountHistory
from .apis.credits import AsyncCredits
from .apis.crm_reporting import AsyncCrmReporting
from .apis.crm_sync import AsyncCrmSync
from .apis.crm_sync_settings import AsyncCrmSyncSettings
from .apis.custom_objects import AsyncCustomObjects
from .apis.deals import AsyncDeals
from .apis.ecommerce import AsyncEcommerce
from .apis.event import AsyncEvent
from .apis.event_tracking_api import AsyncEventTrackingApi
from .apis.failures import AsyncFailures
from .apis.fields import AsyncFields
from .apis.files import AsyncFiles
from .apis.flows import AsyncFlows
from .apis.forms import AsyncForms
from .apis.groups import AsyncGroups
from .apis.insight_cards import AsyncInsightCards
from .apis.lists import AsyncLists
from .apis.locales import AsyncLocales
from .apis.match_all import AsyncMatchAll
from .apis.match_one import AsyncMatchOne
from .apis.messages import AsyncMessages
from .apis.metrics import AsyncMetrics
from .apis.most_recent_count_history import AsyncMostRecentCountHistory
from .apis.notes import AsyncNotes
from .apis.other import AsyncOther
from .apis.personalizations import AsyncPersonalizations
from .apis.recipients import AsyncRecipients
from .apis.saved_responses import AsyncSavedResponses
from .apis.saved_segment_summaries import AsyncSavedSegmentSummaries
from .apis.scores import AsyncScores
from .apis.segments import AsyncSegments
from .apis.site_tracking_api import AsyncSiteTrackingApi
from .apis.tags import AsyncTags
from .apis.tasks import AsyncTasks
from .apis.template_api import AsyncTemplateApi
from .apis.templates import AsyncTemplates
from .apis.users import AsyncUsers
from .apis.webhooks_api import AsyncWebhooksApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseActivecampaignClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncBearerAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncActivecampaignClient(BaseActivecampaignClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sec0: str | Callable[[], Awaitable[str]] | None = None,
        api_token: str | Callable[[], Awaitable[str]] | None = None,
        partner_api_key: str | Callable[[], Awaitable[str]] | None = None,
        partner_jwt_bearer_auth: str | Callable[[], Awaitable[str]] | None = None,
        token_auth: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "ActivecampaignClient/3 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "3"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sec0 is None:
            sec0 = os.environ.get("ACTIVECAMPAIGN_SEC0", "").strip() or None
        if api_token is None:
            api_token = os.environ.get("ACTIVECAMPAIGN_API_TOKEN", "").strip() or None
        if partner_api_key is None:
            partner_api_key = os.environ.get("ACTIVECAMPAIGN_PARTNER_API_KEY", "").strip() or None
        if partner_jwt_bearer_auth is None:
            partner_jwt_bearer_auth = os.environ.get("ACTIVECAMPAIGN_PARTNER_JWT_BEARER_AUTH", "").strip() or None
        if token_auth is None:
            token_auth = os.environ.get("ACTIVECAMPAIGN_TOKEN_AUTH", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sec0=AsyncApiKeyHeaderScheme("Api-Token", sec0) if sec0 is not None else UnconfiguredAuthScheme("sec0"),
            api_token=(
                AsyncApiKeyHeaderScheme("Api-Token", api_token)
                if api_token is not None
                else UnconfiguredAuthScheme("api_token")
            ),
            partner_api_key=(
                AsyncApiKeyHeaderScheme("api-key", partner_api_key)
                if partner_api_key is not None
                else UnconfiguredAuthScheme("partner_api_key")
            ),
            partner_jwt_bearer_auth=(
                AsyncBearerAuthScheme(partner_jwt_bearer_auth)
                if partner_jwt_bearer_auth is not None
                else UnconfiguredAuthScheme("partner_jwt_bearer_auth")
            ),
            token_auth=(
                AsyncApiKeyHeaderScheme("Token", token_auth)
                if token_auth is not None
                else UnconfiguredAuthScheme("token_auth")
            ),
        )

    @cached_property
    def ai(self) -> AsyncAi:
        return AsyncAi(self._raw_client, self._server, self._auth)

    @cached_property
    def ai_customization_documents(self) -> AsyncAiCustomizationDocuments:
        return AsyncAiCustomizationDocuments(self._raw_client, self._server, self._auth)

    @cached_property
    def ai_customization_instructions(self) -> AsyncAiCustomizationInstructions:
        return AsyncAiCustomizationInstructions(self._raw_client, self._server, self._auth)

    @cached_property
    def ai_customization_profiles(self) -> AsyncAiCustomizationProfiles:
        return AsyncAiCustomizationProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def accounts(self) -> AsyncAccounts:
        return AsyncAccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def addresses(self) -> AsyncAddresses:
        return AsyncAddresses(self._raw_client, self._server, self._auth)

    @cached_property
    def automations(self) -> AsyncAutomations:
        return AsyncAutomations(self._raw_client, self._server, self._auth)

    @cached_property
    def branding_api(self) -> AsyncBrandingApi:
        return AsyncBrandingApi(self._raw_client, self._server, self._auth)

    @cached_property
    def broadcasts(self) -> AsyncBroadcasts:
        return AsyncBroadcasts(self._raw_client, self._server, self._auth)

    @cached_property
    def bulk_import(self) -> AsyncBulkImport:
        return AsyncBulkImport(self._raw_client, self._server, self._auth)

    @cached_property
    def crm_reporting(self) -> AsyncCrmReporting:
        return AsyncCrmReporting(self._raw_client, self._server, self._auth)

    @cached_property
    def crm_sync(self) -> AsyncCrmSync:
        return AsyncCrmSync(self._raw_client, self._server, self._auth)

    @cached_property
    def crm_sync_settings(self) -> AsyncCrmSyncSettings:
        return AsyncCrmSyncSettings(self._raw_client, self._server, self._auth)

    @cached_property
    def calendars(self) -> AsyncCalendars:
        return AsyncCalendars(self._raw_client, self._server, self._auth)

    @cached_property
    def campaigns(self) -> AsyncCampaigns:
        return AsyncCampaigns(self._raw_client, self._server, self._auth)

    @cached_property
    def child_account_snapshots(self) -> AsyncChildAccountSnapshots:
        return AsyncChildAccountSnapshots(self._raw_client, self._server, self._auth)

    @cached_property
    def child_accounts(self) -> AsyncChildAccounts:
        return AsyncChildAccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def contacts(self) -> AsyncContacts:
        return AsyncContacts(self._raw_client, self._server, self._auth)

    @cached_property
    def conversations(self) -> AsyncConversations:
        return AsyncConversations(self._raw_client, self._server, self._auth)

    @cached_property
    def count_history(self) -> AsyncCountHistory:
        return AsyncCountHistory(self._raw_client, self._server)

    @cached_property
    def credits(self) -> AsyncCredits:
        return AsyncCredits(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_objects(self) -> AsyncCustomObjects:
        return AsyncCustomObjects(self._raw_client, self._server, self._auth)

    @cached_property
    def deals(self) -> AsyncDeals:
        return AsyncDeals(self._raw_client, self._server, self._auth)

    @cached_property
    def ecommerce(self) -> AsyncEcommerce:
        return AsyncEcommerce(self._raw_client, self._server, self._auth)

    @cached_property
    def event(self) -> AsyncEvent:
        return AsyncEvent(self._raw_client, self._server)

    @cached_property
    def event_tracking_api(self) -> AsyncEventTrackingApi:
        return AsyncEventTrackingApi(self._raw_client, self._server, self._auth)

    @cached_property
    def failures(self) -> AsyncFailures:
        return AsyncFailures(self._raw_client, self._server, self._auth)

    @cached_property
    def fields(self) -> AsyncFields:
        return AsyncFields(self._raw_client, self._server, self._auth)

    @cached_property
    def files(self) -> AsyncFiles:
        return AsyncFiles(self._raw_client, self._server, self._auth)

    @cached_property
    def flows(self) -> AsyncFlows:
        return AsyncFlows(self._raw_client, self._server, self._auth)

    @cached_property
    def forms(self) -> AsyncForms:
        return AsyncForms(self._raw_client, self._server, self._auth)

    @cached_property
    def groups(self) -> AsyncGroups:
        return AsyncGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def insight_cards(self) -> AsyncInsightCards:
        return AsyncInsightCards(self._raw_client, self._server, self._auth)

    @cached_property
    def lists(self) -> AsyncLists:
        return AsyncLists(self._raw_client, self._server, self._auth)

    @cached_property
    def locales(self) -> AsyncLocales:
        return AsyncLocales(self._raw_client, self._server, self._auth)

    @cached_property
    def match_all(self) -> AsyncMatchAll:
        return AsyncMatchAll(self._raw_client, self._server)

    @cached_property
    def match_one(self) -> AsyncMatchOne:
        return AsyncMatchOne(self._raw_client, self._server, self._auth)

    @cached_property
    def messages(self) -> AsyncMessages:
        return AsyncMessages(self._raw_client, self._server, self._auth)

    @cached_property
    def metrics(self) -> AsyncMetrics:
        return AsyncMetrics(self._raw_client, self._server, self._auth)

    @cached_property
    def most_recent_count_history(self) -> AsyncMostRecentCountHistory:
        return AsyncMostRecentCountHistory(self._raw_client, self._server)

    @cached_property
    def notes(self) -> AsyncNotes:
        return AsyncNotes(self._raw_client, self._server, self._auth)

    @cached_property
    def other(self) -> AsyncOther:
        return AsyncOther(self._raw_client, self._server, self._auth)

    @cached_property
    def personalizations(self) -> AsyncPersonalizations:
        return AsyncPersonalizations(self._raw_client, self._server, self._auth)

    @cached_property
    def recipients(self) -> AsyncRecipients:
        return AsyncRecipients(self._raw_client, self._server, self._auth)

    @cached_property
    def saved_responses(self) -> AsyncSavedResponses:
        return AsyncSavedResponses(self._raw_client, self._server, self._auth)

    @cached_property
    def saved_segment_summaries(self) -> AsyncSavedSegmentSummaries:
        return AsyncSavedSegmentSummaries(self._raw_client, self._server, self._auth)

    @cached_property
    def scores(self) -> AsyncScores:
        return AsyncScores(self._raw_client, self._server, self._auth)

    @cached_property
    def segments(self) -> AsyncSegments:
        return AsyncSegments(self._raw_client, self._server, self._auth)

    @cached_property
    def site_tracking_api(self) -> AsyncSiteTrackingApi:
        return AsyncSiteTrackingApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def tasks(self) -> AsyncTasks:
        return AsyncTasks(self._raw_client, self._server, self._auth)

    @cached_property
    def template_api(self) -> AsyncTemplateApi:
        return AsyncTemplateApi(self._raw_client, self._server)

    @cached_property
    def templates(self) -> AsyncTemplates:
        return AsyncTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def users(self) -> AsyncUsers:
        return AsyncUsers(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_api(self) -> AsyncWebhooksApi:
        return AsyncWebhooksApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncActivecampaignClient

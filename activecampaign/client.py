from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.accounts import Accounts
from .apis.addresses import Addresses
from .apis.ai import Ai
from .apis.ai_customization_documents import AiCustomizationDocuments
from .apis.ai_customization_instructions import AiCustomizationInstructions
from .apis.ai_customization_profiles import AiCustomizationProfiles
from .apis.automations import Automations
from .apis.branding_api import BrandingApi
from .apis.broadcasts import Broadcasts
from .apis.bulk_import import BulkImport
from .apis.calendars import Calendars
from .apis.campaigns import Campaigns
from .apis.child_account_snapshots import ChildAccountSnapshots
from .apis.child_accounts import ChildAccounts
from .apis.contacts import Contacts
from .apis.conversations import Conversations
from .apis.count_history import CountHistory
from .apis.credits import Credits
from .apis.crm_reporting import CrmReporting
from .apis.crm_sync import CrmSync
from .apis.crm_sync_settings import CrmSyncSettings
from .apis.custom_objects import CustomObjects
from .apis.deals import Deals
from .apis.ecommerce import Ecommerce
from .apis.event import Event
from .apis.event_tracking_api import EventTrackingApi
from .apis.failures import Failures
from .apis.fields import Fields
from .apis.files import Files
from .apis.flows import Flows
from .apis.forms import Forms
from .apis.groups import Groups
from .apis.insight_cards import InsightCards
from .apis.lists import Lists
from .apis.locales import Locales
from .apis.match_all import MatchAll
from .apis.match_one import MatchOne
from .apis.messages import Messages
from .apis.metrics import Metrics
from .apis.most_recent_count_history import MostRecentCountHistory
from .apis.notes import Notes
from .apis.other import Other
from .apis.personalizations import Personalizations
from .apis.recipients import Recipients
from .apis.saved_responses import SavedResponses
from .apis.saved_segment_summaries import SavedSegmentSummaries
from .apis.scores import Scores
from .apis.segments import Segments
from .apis.site_tracking_api import SiteTrackingApi
from .apis.tags import Tags
from .apis.tasks import Tasks
from .apis.template_api import TemplateApi
from .apis.templates import Templates
from .apis.users import Users
from .apis.webhooks_api import WebhooksApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseActivecampaignClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    BearerAuthScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class ActivecampaignClient(BaseActivecampaignClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sec0: str | Callable[[], str] | None = None,
        api_token: str | Callable[[], str] | None = None,
        partner_api_key: str | Callable[[], str] | None = None,
        partner_jwt_bearer_auth: str | Callable[[], str] | None = None,
        token_auth: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sec0=ApiKeyHeaderScheme("Api-Token", sec0) if sec0 is not None else UnconfiguredAuthScheme("sec0"),
            api_token=(
                ApiKeyHeaderScheme("Api-Token", api_token)
                if api_token is not None
                else UnconfiguredAuthScheme("api_token")
            ),
            partner_api_key=(
                ApiKeyHeaderScheme("api-key", partner_api_key)
                if partner_api_key is not None
                else UnconfiguredAuthScheme("partner_api_key")
            ),
            partner_jwt_bearer_auth=(
                BearerAuthScheme(partner_jwt_bearer_auth)
                if partner_jwt_bearer_auth is not None
                else UnconfiguredAuthScheme("partner_jwt_bearer_auth")
            ),
            token_auth=(
                ApiKeyHeaderScheme("Token", token_auth)
                if token_auth is not None
                else UnconfiguredAuthScheme("token_auth")
            ),
        )

    @cached_property
    def ai(self) -> Ai:
        return Ai(self._raw_client, self._server, self._auth)

    @cached_property
    def ai_customization_documents(self) -> AiCustomizationDocuments:
        return AiCustomizationDocuments(self._raw_client, self._server, self._auth)

    @cached_property
    def ai_customization_instructions(self) -> AiCustomizationInstructions:
        return AiCustomizationInstructions(self._raw_client, self._server, self._auth)

    @cached_property
    def ai_customization_profiles(self) -> AiCustomizationProfiles:
        return AiCustomizationProfiles(self._raw_client, self._server, self._auth)

    @cached_property
    def accounts(self) -> Accounts:
        return Accounts(self._raw_client, self._server, self._auth)

    @cached_property
    def addresses(self) -> Addresses:
        return Addresses(self._raw_client, self._server, self._auth)

    @cached_property
    def automations(self) -> Automations:
        return Automations(self._raw_client, self._server, self._auth)

    @cached_property
    def branding_api(self) -> BrandingApi:
        return BrandingApi(self._raw_client, self._server, self._auth)

    @cached_property
    def broadcasts(self) -> Broadcasts:
        return Broadcasts(self._raw_client, self._server, self._auth)

    @cached_property
    def bulk_import(self) -> BulkImport:
        return BulkImport(self._raw_client, self._server, self._auth)

    @cached_property
    def crm_reporting(self) -> CrmReporting:
        return CrmReporting(self._raw_client, self._server, self._auth)

    @cached_property
    def crm_sync(self) -> CrmSync:
        return CrmSync(self._raw_client, self._server, self._auth)

    @cached_property
    def crm_sync_settings(self) -> CrmSyncSettings:
        return CrmSyncSettings(self._raw_client, self._server, self._auth)

    @cached_property
    def calendars(self) -> Calendars:
        return Calendars(self._raw_client, self._server, self._auth)

    @cached_property
    def campaigns(self) -> Campaigns:
        return Campaigns(self._raw_client, self._server, self._auth)

    @cached_property
    def child_account_snapshots(self) -> ChildAccountSnapshots:
        return ChildAccountSnapshots(self._raw_client, self._server, self._auth)

    @cached_property
    def child_accounts(self) -> ChildAccounts:
        return ChildAccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def contacts(self) -> Contacts:
        return Contacts(self._raw_client, self._server, self._auth)

    @cached_property
    def conversations(self) -> Conversations:
        return Conversations(self._raw_client, self._server, self._auth)

    @cached_property
    def count_history(self) -> CountHistory:
        return CountHistory(self._raw_client, self._server)

    @cached_property
    def credits(self) -> Credits:
        return Credits(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_objects(self) -> CustomObjects:
        return CustomObjects(self._raw_client, self._server, self._auth)

    @cached_property
    def deals(self) -> Deals:
        return Deals(self._raw_client, self._server, self._auth)

    @cached_property
    def ecommerce(self) -> Ecommerce:
        return Ecommerce(self._raw_client, self._server, self._auth)

    @cached_property
    def event(self) -> Event:
        return Event(self._raw_client, self._server)

    @cached_property
    def event_tracking_api(self) -> EventTrackingApi:
        return EventTrackingApi(self._raw_client, self._server, self._auth)

    @cached_property
    def failures(self) -> Failures:
        return Failures(self._raw_client, self._server, self._auth)

    @cached_property
    def fields(self) -> Fields:
        return Fields(self._raw_client, self._server, self._auth)

    @cached_property
    def files(self) -> Files:
        return Files(self._raw_client, self._server, self._auth)

    @cached_property
    def flows(self) -> Flows:
        return Flows(self._raw_client, self._server, self._auth)

    @cached_property
    def forms(self) -> Forms:
        return Forms(self._raw_client, self._server, self._auth)

    @cached_property
    def groups(self) -> Groups:
        return Groups(self._raw_client, self._server, self._auth)

    @cached_property
    def insight_cards(self) -> InsightCards:
        return InsightCards(self._raw_client, self._server, self._auth)

    @cached_property
    def lists(self) -> Lists:
        return Lists(self._raw_client, self._server, self._auth)

    @cached_property
    def locales(self) -> Locales:
        return Locales(self._raw_client, self._server, self._auth)

    @cached_property
    def match_all(self) -> MatchAll:
        return MatchAll(self._raw_client, self._server)

    @cached_property
    def match_one(self) -> MatchOne:
        return MatchOne(self._raw_client, self._server, self._auth)

    @cached_property
    def messages(self) -> Messages:
        return Messages(self._raw_client, self._server, self._auth)

    @cached_property
    def metrics(self) -> Metrics:
        return Metrics(self._raw_client, self._server, self._auth)

    @cached_property
    def most_recent_count_history(self) -> MostRecentCountHistory:
        return MostRecentCountHistory(self._raw_client, self._server)

    @cached_property
    def notes(self) -> Notes:
        return Notes(self._raw_client, self._server, self._auth)

    @cached_property
    def other(self) -> Other:
        return Other(self._raw_client, self._server, self._auth)

    @cached_property
    def personalizations(self) -> Personalizations:
        return Personalizations(self._raw_client, self._server, self._auth)

    @cached_property
    def recipients(self) -> Recipients:
        return Recipients(self._raw_client, self._server, self._auth)

    @cached_property
    def saved_responses(self) -> SavedResponses:
        return SavedResponses(self._raw_client, self._server, self._auth)

    @cached_property
    def saved_segment_summaries(self) -> SavedSegmentSummaries:
        return SavedSegmentSummaries(self._raw_client, self._server, self._auth)

    @cached_property
    def scores(self) -> Scores:
        return Scores(self._raw_client, self._server, self._auth)

    @cached_property
    def segments(self) -> Segments:
        return Segments(self._raw_client, self._server, self._auth)

    @cached_property
    def site_tracking_api(self) -> SiteTrackingApi:
        return SiteTrackingApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def tasks(self) -> Tasks:
        return Tasks(self._raw_client, self._server, self._auth)

    @cached_property
    def template_api(self) -> TemplateApi:
        return TemplateApi(self._raw_client, self._server)

    @cached_property
    def templates(self) -> Templates:
        return Templates(self._raw_client, self._server, self._auth)

    @cached_property
    def users(self) -> Users:
        return Users(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_api(self) -> WebhooksApi:
        return WebhooksApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = ActivecampaignClient

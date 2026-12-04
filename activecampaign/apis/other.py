from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.add_domain_to_whitelist_error import AddDomainToWhitelistErrorBody, add_domain_to_whitelist_error_mapper
from ..errors.delete_connection_error import DeleteConnectionErrorBody, delete_connection_error_mapper
from ..errors.get_a_single_record_using_external_id_error import (
    GetASingleRecordUsingExternalIdErrorBody,
    get_a_single_record_using_external_id_error_mapper,
)
from ..errors.get_connection_error import GetConnectionErrorBody, get_connection_error_mapper
from ..errors.get_editor_markup_error import GetEditorMarkupErrorBody, get_editor_markup_error_mapper
from ..errors.list_all_connections_error import ListAllConnectionsErrorBody, list_all_connections_error_mapper
from ..errors.list_all_email_activities_error import (
    ListAllEmailActivitiesErrorBody,
    list_all_email_activities_error_mapper,
)
from ..errors.list_contact_activities_error import ListContactActivitiesErrorBody, list_contact_activities_error_mapper
from ..errors.local_events_error import LocalEventsErrorBody, local_events_error_mapper
from ..errors.personalization_tags_error import PersonalizationTagsErrorBody, personalization_tags_error_mapper
from ..errors.retrieve_a_contacts_geo_ip_address_error import (
    RetrieveAContactsGeoIpAddressErrorBody,
    retrieve_a_contacts_geo_ip_address_error_mapper,
)
from ..errors.set_config_error import SetConfigErrorBody, set_config_error_mapper
from ..errors.stripo_config_error import StripoConfigErrorBody, stripo_config_error_mapper
from ..errors.update_connection_error import UpdateConnectionErrorBody, update_connection_error_mapper
from ..models.configs_response import ConfigsResponse
from ..models.connections_request import ConnectionsRequest, ConnectionsRequestDict
from ..models.connections_request_update_connection import (
    ConnectionsRequestUpdateConnection,
    ConnectionsRequestUpdateConnectionDict,
)
from ..models.connections_response import ConnectionsResponse
from ..models.connections_response_list_all_connections import ConnectionsResponseListAllConnections
from ..models.connections_response_update_connection import ConnectionsResponseUpdateConnection
from ..models.content_editor_markup_response import ContentEditorMarkupResponse
from ..models.geo_ips_geo_address_response import GeoIpsGeoAddressResponse
from ..models.localevent_request import LocaleventRequest, LocaleventRequestDict
from ..models.prism_url_whitelistings_request import PrismUrlWhitelistingsRequest, PrismUrlWhitelistingsRequestDict
from ..models.prism_url_whitelistings_response import PrismUrlWhitelistingsResponse
from ..models.records_external_response import RecordsExternalResponse
from ..models.stripo_config_response import StripoConfigResponse
from ..models.stripo_personalization_tags_response import StripoPersonalizationTagsResponse
from ..models.tracking_logs_contact_response import TrackingLogsContactResponse
from ..server.server import Server


class Other:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OtherWithRawResponse(client, server, auth)

    def add_domain_to_whitelist(
        self,
        *,
        body: PrismUrlWhitelistingsRequest | PrismUrlWhitelistingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Add a domain to the site tracking whitelist

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: 400 Conflict ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(self._with_raw_response.add_domain_to_whitelist(body=body, request_options=request_options))

    def create_connection(
        self,
        *,
        body: ConnectionsRequest | ConnectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ConnectionsResponse:
        """Create a new connection resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_connection(body=body, request_options=request_options))

    def delete_connection(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete an existing connection resource.

        Args:
            id_: The id of the connection to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.delete_connection(id_, request_options=request_options))

    def get_a_single_record_using_external_id(
        self, schemd_id: str, external_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> RecordsExternalResponse:
        """Send a ``GET`` request.

        Args:
            schemd_id: ID of schema
            external_id: External ID for record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``RecordsExternal400ErrorGetASingleRecordUsingExternalId | RawError``."""
        return unwrap(
            self._with_raw_response.get_a_single_record_using_external_id(
                schemd_id, external_id, request_options=request_options
            ),
        )

    def get_connection(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ConnectionsResponse:
        """Retrieve an existing connection resource.

        Args:
            id_: The id of the connection to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_connection(id_, request_options=request_options))

    def get_contact_by_event_id(
        self, event_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> TrackingLogsContactResponse:
        """Get the contact that was involved in an event.

        Args:
            event_id: The Event's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_contact_by_event_id(event_id, request_options=request_options))

    def get_editor_markup(
        self, message_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContentEditorMarkupResponse:
        """Get Editor Markup

        Args:
            message_id: required
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContentEditorMarkup404ErrorGetEditorMarkup | RawError``."""
        return unwrap(self._with_raw_response.get_editor_markup(message_id, request_options=request_options))

    def list_all_connections(
        self,
        *,
        filters_service: str | None = None,
        filters_externalid: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ConnectionsResponseListAllConnections:
        """List all existing connection resources.

        Args:
            filters_service: Filter by the external service name.
            filters_externalid: Filter by the external id associated with a connection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_connections(
                filters_service=filters_service, filters_externalid=filters_externalid, request_options=request_options
            ),
        )

    def list_all_email_activities(
        self,
        *,
        filters_subscriberid: int | None = None,
        filters_deal_id: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            filters_subscriberid: Set this parameter to return only email activities belonging to a given subscriber.
            filters_deal_id: Set this parameter to return only email activities belonging to a given deal.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_email_activities(
                filters_subscriberid=filters_subscriberid,
                filters_deal_id=filters_deal_id,
                request_options=request_options,
            ),
        )

    def list_all_whitelisted_domains(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> PrismUrlWhitelistingsResponse:
        """List of all whitelisted site tracking domains

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_all_whitelisted_domains(request_options=request_options))

    def list_contact_activities(
        self,
        *,
        contact: int | None = None,
        after: Date | None = None,
        include: str | None = "activities to include",
        orders_tstamp: str | None = None,
        emails: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """View your contact's recent activity. The activity is generated when a contact is retrieved via
        /api/3/contacts/[contactID]. This endpoint should be used after retrieving a contact to obtain the latest data.
        This is useful for searching for contacts that match certain criteria - such as being part of a certain list, or
        having a specific custom field value.

        Args:
            contact: Required Contact ID
            after: Filter for activities after a specific DateTime
            include: Activities to include: notes, notes.user, recipients, recipients.recipient, reference,
                reference.automation, reference.campaign, reference.campaign.campaignList,
                reference.campaign.campaignMessage, reference.campaignMessage, reference.contact, reference.contactList,
                reference.contactList.list, reference.deal, reference.deal.contact, reference.dealTasktype,
                reference.link, reference.list, reference.log, reference.log.campaign, reference.log.contact,
                reference.log.message, reference.message, reference.note, reference.sms, reference.sms.automation, user
            orders_tstamp: Order activities by tstamp
            emails: FALSE: Excludes email data fields under each activity. No specific connection to emails is mentioned
                in the JSON data.​ TRUE: Returns deal activities that include email data fields like "connection_email."
                Each deal activity specifies the addition of email connection information along with timestamps and
                relevant metadata.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_contact_activities(
                contact=contact,
                after=after,
                include=include,
                orders_tstamp=orders_tstamp,
                emails=emails,
                request_options=request_options,
            ),
        )

    def local_events(
        self,
        *,
        body: LocaleventRequest | LocaleventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Published by TrackCmp. Creates an em_local_event row in production database.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 403 ``error`` is ``Localevent403ErrorLocalEvents | RawError``."""
        return unwrap(self._with_raw_response.local_events(body=body, request_options=request_options))

    def personalization_tags(
        self,
        *,
        scope: str | None = None,
        campaign_id: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[StripoPersonalizationTagsResponse]:
        """Send a ``GET`` request.

        Args:
            scope: (optional) Comma separated values:
                contacts,accounts,deals,customobjects,message,messageVariables,social,surveymonkey,dropbox,ecom
            campaign_id: (optional)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.personalization_tags(
                scope=scope, campaign_id=campaign_id, request_options=request_options
            ),
        )

    def remove_domain_from_whitelist(
        self, *, domain_id: str = "", request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Remove a domain from the site tracking whitelist

        Args:
            domain_id: The id of the whitelisted domain. Can be retrieved using the GET /prism/urlWhitelistings endpoint
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            204

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.remove_domain_from_whitelist(domain_id=domain_id, request_options=request_options)
        )

    def retrieve_a_contacts_geo_ip_address(
        self, geo_address_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> GeoIpsGeoAddressResponse:
        """Send a ``GET`` request.

        Args:
            geo_address_id: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``GeoIpsGeoAddress404ErrorRetrieveAContactsGeoIpAddress | RawError``."""
        return unwrap(
            self._with_raw_response.retrieve_a_contacts_geo_ip_address(geo_address_id, request_options=request_options)
        )

    def set_config(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ConfigsResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the config to edit
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Configs404ErrorSetConfig | RawError``."""
        return unwrap(self._with_raw_response.set_config(id_, request_options=request_options))

    def stripo_config(
        self, *, campaign_id: int | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> StripoConfigResponse:
        """Send a ``GET`` request.

        Args:
            campaign_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``StripoConfig422ErrorStripoConfig | RawError``."""
        return unwrap(self._with_raw_response.stripo_config(campaign_id=campaign_id, request_options=request_options))

    def update_connection(
        self,
        id_: str,
        *,
        body: ConnectionsRequestUpdateConnection | ConnectionsRequestUpdateConnectionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ConnectionsResponseUpdateConnection:
        """Update an existing connection resource.

        Args:
            id_: The id of the connection to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.update_connection(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> OtherWithRawResponse:
        return self._with_raw_response


class AsyncOther:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOtherWithRawResponse(client, server, auth)

    async def add_domain_to_whitelist(
        self,
        *,
        body: PrismUrlWhitelistingsRequest | PrismUrlWhitelistingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Add a domain to the site tracking whitelist

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: 400 Conflict ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(await self._with_raw_response.add_domain_to_whitelist(body=body, request_options=request_options))

    async def create_connection(
        self,
        *,
        body: ConnectionsRequest | ConnectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ConnectionsResponse:
        """Create a new connection resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_connection(body=body, request_options=request_options))

    async def delete_connection(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing connection resource.

        Args:
            id_: The id of the connection to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.delete_connection(id_, request_options=request_options))

    async def get_a_single_record_using_external_id(
        self, schemd_id: str, external_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RecordsExternalResponse:
        """Send a ``GET`` request.

        Args:
            schemd_id: ID of schema
            external_id: External ID for record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``RecordsExternal400ErrorGetASingleRecordUsingExternalId | RawError``."""
        return unwrap(
            await self._with_raw_response.get_a_single_record_using_external_id(
                schemd_id, external_id, request_options=request_options
            ),
        )

    async def get_connection(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ConnectionsResponse:
        """Retrieve an existing connection resource.

        Args:
            id_: The id of the connection to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_connection(id_, request_options=request_options))

    async def get_contact_by_event_id(
        self, event_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TrackingLogsContactResponse:
        """Get the contact that was involved in an event.

        Args:
            event_id: The Event's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_contact_by_event_id(event_id, request_options=request_options))

    async def get_editor_markup(
        self, message_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContentEditorMarkupResponse:
        """Get Editor Markup

        Args:
            message_id: required
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContentEditorMarkup404ErrorGetEditorMarkup | RawError``."""
        return unwrap(await self._with_raw_response.get_editor_markup(message_id, request_options=request_options))

    async def list_all_connections(
        self,
        *,
        filters_service: str | None = None,
        filters_externalid: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ConnectionsResponseListAllConnections:
        """List all existing connection resources.

        Args:
            filters_service: Filter by the external service name.
            filters_externalid: Filter by the external id associated with a connection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_connections(
                filters_service=filters_service, filters_externalid=filters_externalid, request_options=request_options
            ),
        )

    async def list_all_email_activities(
        self,
        *,
        filters_subscriberid: int | None = None,
        filters_deal_id: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            filters_subscriberid: Set this parameter to return only email activities belonging to a given subscriber.
            filters_deal_id: Set this parameter to return only email activities belonging to a given deal.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_email_activities(
                filters_subscriberid=filters_subscriberid,
                filters_deal_id=filters_deal_id,
                request_options=request_options,
            ),
        )

    async def list_all_whitelisted_domains(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PrismUrlWhitelistingsResponse:
        """List of all whitelisted site tracking domains

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_all_whitelisted_domains(request_options=request_options))

    async def list_contact_activities(
        self,
        *,
        contact: int | None = None,
        after: Date | None = None,
        include: str | None = "activities to include",
        orders_tstamp: str | None = None,
        emails: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """View your contact's recent activity. The activity is generated when a contact is retrieved via
        /api/3/contacts/[contactID]. This endpoint should be used after retrieving a contact to obtain the latest data.
        This is useful for searching for contacts that match certain criteria - such as being part of a certain list, or
        having a specific custom field value.

        Args:
            contact: Required Contact ID
            after: Filter for activities after a specific DateTime
            include: Activities to include: notes, notes.user, recipients, recipients.recipient, reference,
                reference.automation, reference.campaign, reference.campaign.campaignList,
                reference.campaign.campaignMessage, reference.campaignMessage, reference.contact, reference.contactList,
                reference.contactList.list, reference.deal, reference.deal.contact, reference.dealTasktype,
                reference.link, reference.list, reference.log, reference.log.campaign, reference.log.contact,
                reference.log.message, reference.message, reference.note, reference.sms, reference.sms.automation, user
            orders_tstamp: Order activities by tstamp
            emails: FALSE: Excludes email data fields under each activity. No specific connection to emails is mentioned
                in the JSON data.​ TRUE: Returns deal activities that include email data fields like "connection_email."
                Each deal activity specifies the addition of email connection information along with timestamps and
                relevant metadata.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_contact_activities(
                contact=contact,
                after=after,
                include=include,
                orders_tstamp=orders_tstamp,
                emails=emails,
                request_options=request_options,
            ),
        )

    async def local_events(
        self,
        *,
        body: LocaleventRequest | LocaleventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Published by TrackCmp. Creates an em_local_event row in production database.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 403 ``error`` is ``Localevent403ErrorLocalEvents | RawError``."""
        return unwrap(await self._with_raw_response.local_events(body=body, request_options=request_options))

    async def personalization_tags(
        self,
        *,
        scope: str | None = None,
        campaign_id: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[StripoPersonalizationTagsResponse]:
        """Send a ``GET`` request.

        Args:
            scope: (optional) Comma separated values:
                contacts,accounts,deals,customobjects,message,messageVariables,social,surveymonkey,dropbox,ecom
            campaign_id: (optional)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.personalization_tags(
                scope=scope, campaign_id=campaign_id, request_options=request_options
            ),
        )

    async def remove_domain_from_whitelist(
        self, *, domain_id: str = "", request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Remove a domain from the site tracking whitelist

        Args:
            domain_id: The id of the whitelisted domain. Can be retrieved using the GET /prism/urlWhitelistings endpoint
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            204

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_domain_from_whitelist(
                domain_id=domain_id, request_options=request_options
            ),
        )

    async def retrieve_a_contacts_geo_ip_address(
        self, geo_address_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GeoIpsGeoAddressResponse:
        """Send a ``GET`` request.

        Args:
            geo_address_id: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``GeoIpsGeoAddress404ErrorRetrieveAContactsGeoIpAddress | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_a_contacts_geo_ip_address(
                geo_address_id, request_options=request_options
            ),
        )

    async def set_config(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ConfigsResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the config to edit
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Configs404ErrorSetConfig | RawError``."""
        return unwrap(await self._with_raw_response.set_config(id_, request_options=request_options))

    async def stripo_config(
        self, *, campaign_id: int | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StripoConfigResponse:
        """Send a ``GET`` request.

        Args:
            campaign_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``StripoConfig422ErrorStripoConfig | RawError``."""
        return unwrap(
            await self._with_raw_response.stripo_config(campaign_id=campaign_id, request_options=request_options)
        )

    async def update_connection(
        self,
        id_: str,
        *,
        body: ConnectionsRequestUpdateConnection | ConnectionsRequestUpdateConnectionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ConnectionsResponseUpdateConnection:
        """Update an existing connection resource.

        Args:
            id_: The id of the connection to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.update_connection(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOtherWithRawResponse:
        return self._with_raw_response


class OtherWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_domain_to_whitelist(
        self,
        *,
        body: PrismUrlWhitelistingsRequest | PrismUrlWhitelistingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, AddDomainToWhitelistErrorBody]:
        """Add a domain to the site tracking whitelist

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/prism/urlWhitelistings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PrismUrlWhitelistingsRequest | PrismUrlWhitelistingsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=add_domain_to_whitelist_error_mapper,
            request_options=request_options,
        )

    def create_connection(
        self,
        *,
        body: ConnectionsRequest | ConnectionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ConnectionsResponse, RawError]:
        """Create a new connection resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectionsRequest | ConnectionsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ConnectionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_connection(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteConnectionErrorBody]:
        """Delete an existing connection resource.

        Args:
            id_: The id of the connection to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/connections/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    def get_a_single_record_using_external_id(
        self, schemd_id: str, external_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RecordsExternalResponse, GetASingleRecordUsingExternalIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            schemd_id: ID of schema
            external_id: External ID for record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/records/{schemdId}/external/{externalId}"),
            path_params=[param[str]("schemdId", schemd_id), param[str]("externalId", external_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[RecordsExternalResponse],
            error_mapper=get_a_single_record_using_external_id_error_mapper,
            request_options=request_options,
        )

    def get_connection(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ConnectionsResponse, GetConnectionErrorBody]:
        """Retrieve an existing connection resource.

        Args:
            id_: The id of the connection to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connections/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ConnectionsResponse],
            error_mapper=get_connection_error_mapper,
            request_options=request_options,
        )

    def get_contact_by_event_id(
        self, event_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TrackingLogsContactResponse, RawError]:
        """Get the contact that was involved in an event.

        Args:
            event_id: The Event's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/trackingLogs/{eventId}/contact"),
            path_params=[param[str]("eventId", event_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TrackingLogsContactResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_editor_markup(
        self, message_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContentEditorMarkupResponse, GetEditorMarkupErrorBody]:
        """Get Editor Markup

        Args:
            message_id: required
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/content/editorMarkup/{messageId}"),
            path_params=[param[int]("messageId", message_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContentEditorMarkupResponse],
            error_mapper=get_editor_markup_error_mapper,
            request_options=request_options,
        )

    def list_all_connections(
        self,
        *,
        filters_service: str | None = None,
        filters_externalid: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ConnectionsResponseListAllConnections, ListAllConnectionsErrorBody]:
        """List all existing connection resources.

        Args:
            filters_service: Filter by the external service name.
            filters_externalid: Filter by the external id associated with a connection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connections"),
            query_params=[
                param[str | None]("filters[service]", filters_service),
                param[str | None]("filters[externalid]", filters_externalid),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ConnectionsResponseListAllConnections],
            error_mapper=list_all_connections_error_mapper,
            request_options=request_options,
        )

    def list_all_email_activities(
        self,
        *,
        filters_subscriberid: int | None = None,
        filters_deal_id: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ListAllEmailActivitiesErrorBody]:
        """Send a ``GET`` request.

        Args:
            filters_subscriberid: Set this parameter to return only email activities belonging to a given subscriber.
            filters_deal_id: Set this parameter to return only email activities belonging to a given deal.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/emailActivities"),
            query_params=[
                param[int | None]("filters[subscriberid]", filters_subscriberid),
                param[int | None]("filters[dealId]", filters_deal_id),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=list_all_email_activities_error_mapper,
            request_options=request_options,
        )

    def list_all_whitelisted_domains(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PrismUrlWhitelistingsResponse, RawError]:
        """List of all whitelisted site tracking domains

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/prism/urlWhitelistings"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[PrismUrlWhitelistingsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_contact_activities(
        self,
        *,
        contact: int | None = None,
        after: Date | None = None,
        include: str | None = "activities to include",
        orders_tstamp: str | None = None,
        emails: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, ListContactActivitiesErrorBody]:
        """View your contact's recent activity. The activity is generated when a contact is retrieved via
        /api/3/contacts/[contactID]. This endpoint should be used after retrieving a contact to obtain the latest data.
        This is useful for searching for contacts that match certain criteria - such as being part of a certain list, or
        having a specific custom field value.

        Args:
            contact: Required Contact ID
            after: Filter for activities after a specific DateTime
            include: Activities to include: notes, notes.user, recipients, recipients.recipient, reference,
                reference.automation, reference.campaign, reference.campaign.campaignList,
                reference.campaign.campaignMessage, reference.campaignMessage, reference.contact, reference.contactList,
                reference.contactList.list, reference.deal, reference.deal.contact, reference.dealTasktype,
                reference.link, reference.list, reference.log, reference.log.campaign, reference.log.contact,
                reference.log.message, reference.message, reference.note, reference.sms, reference.sms.automation, user
            orders_tstamp: Order activities by tstamp
            emails: FALSE: Excludes email data fields under each activity. No specific connection to emails is mentioned
                in the JSON data.​ TRUE: Returns deal activities that include email data fields like "connection_email."
                Each deal activity specifies the addition of email connection information along with timestamps and
                relevant metadata.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/activities"),
            query_params=[
                param[int | None]("contact", contact),
                param[Date | None]("after", after),
                param[str | None]("include", include),
                param[str | None]("orders[tstamp]", orders_tstamp),
                param[bool | None]("emails", emails),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=list_contact_activities_error_mapper,
            request_options=request_options,
        )

    def local_events(
        self,
        *,
        body: LocaleventRequest | LocaleventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], LocalEventsErrorBody]:
        """Published by TrackCmp. Creates an em_local_event row in production database.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/localevent"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LocaleventRequest | LocaleventRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=local_events_error_mapper,
            request_options=request_options,
        )

    def personalization_tags(
        self,
        *,
        scope: str | None = None,
        campaign_id: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[StripoPersonalizationTagsResponse], PersonalizationTagsErrorBody]:
        """Send a ``GET`` request.

        Args:
            scope: (optional) Comma separated values:
                contacts,accounts,deals,customobjects,message,messageVariables,social,surveymonkey,dropbox,ecom
            campaign_id: (optional)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/stripo/personalizationTags"),
            query_params=[param[str | None]("scope", scope), param[int | None]("campaignId", campaign_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[list[StripoPersonalizationTagsResponse]],
            error_mapper=personalization_tags_error_mapper,
            request_options=request_options,
        )

    def remove_domain_from_whitelist(
        self, *, domain_id: str = "", request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Remove a domain from the site tracking whitelist

        Args:
            domain_id: The id of the whitelisted domain. Can be retrieved using the GET /prism/urlWhitelistings endpoint
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/prism/urlWhitelistings/{domain_id}"),
            path_params=[param[str]("domain_id", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def retrieve_a_contacts_geo_ip_address(
        self, geo_address_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GeoIpsGeoAddressResponse, RetrieveAContactsGeoIpAddressErrorBody]:
        """Send a ``GET`` request.

        Args:
            geo_address_id: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/geoIps/{geoAddressID}/geoAddress"),
            path_params=[param[int]("geoAddressID", geo_address_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[GeoIpsGeoAddressResponse],
            error_mapper=retrieve_a_contacts_geo_ip_address_error_mapper,
            request_options=request_options,
        )

    def set_config(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ConfigsResponse, SetConfigErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the config to edit
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/configs/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ConfigsResponse],
            error_mapper=set_config_error_mapper,
            request_options=request_options,
        )

    def stripo_config(
        self, *, campaign_id: int | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StripoConfigResponse, StripoConfigErrorBody]:
        """Send a ``GET`` request.

        Args:
            campaign_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/stripo/config"),
            query_params=[param[int | None]("campaignId", campaign_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[StripoConfigResponse],
            error_mapper=stripo_config_error_mapper,
            request_options=request_options,
        )

    def update_connection(
        self,
        id_: str,
        *,
        body: ConnectionsRequestUpdateConnection | ConnectionsRequestUpdateConnectionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ConnectionsResponseUpdateConnection, UpdateConnectionErrorBody]:
        """Update an existing connection resource.

        Args:
            id_: The id of the connection to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/connections/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectionsRequestUpdateConnection | ConnectionsRequestUpdateConnectionDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ConnectionsResponseUpdateConnection],
            error_mapper=update_connection_error_mapper,
            request_options=request_options,
        )


class AsyncOtherWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_domain_to_whitelist(
        self,
        *,
        body: PrismUrlWhitelistingsRequest | PrismUrlWhitelistingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, AddDomainToWhitelistErrorBody]:
        """Add a domain to the site tracking whitelist

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/prism/urlWhitelistings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PrismUrlWhitelistingsRequest | PrismUrlWhitelistingsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=add_domain_to_whitelist_error_mapper,
            request_options=request_options,
        )

    async def create_connection(
        self,
        *,
        body: ConnectionsRequest | ConnectionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ConnectionsResponse, RawError]:
        """Create a new connection resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connections"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectionsRequest | ConnectionsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ConnectionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_connection(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteConnectionErrorBody]:
        """Delete an existing connection resource.

        Args:
            id_: The id of the connection to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/connections/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_connection_error_mapper,
            request_options=request_options,
        )

    async def get_a_single_record_using_external_id(
        self, schemd_id: str, external_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RecordsExternalResponse, GetASingleRecordUsingExternalIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            schemd_id: ID of schema
            external_id: External ID for record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/records/{schemdId}/external/{externalId}"),
            path_params=[param[str]("schemdId", schemd_id), param[str]("externalId", external_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[RecordsExternalResponse],
            error_mapper=get_a_single_record_using_external_id_error_mapper,
            request_options=request_options,
        )

    async def get_connection(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ConnectionsResponse, GetConnectionErrorBody]:
        """Retrieve an existing connection resource.

        Args:
            id_: The id of the connection to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connections/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ConnectionsResponse],
            error_mapper=get_connection_error_mapper,
            request_options=request_options,
        )

    async def get_contact_by_event_id(
        self, event_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TrackingLogsContactResponse, RawError]:
        """Get the contact that was involved in an event.

        Args:
            event_id: The Event's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/trackingLogs/{eventId}/contact"),
            path_params=[param[str]("eventId", event_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TrackingLogsContactResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_editor_markup(
        self, message_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContentEditorMarkupResponse, GetEditorMarkupErrorBody]:
        """Get Editor Markup

        Args:
            message_id: required
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/content/editorMarkup/{messageId}"),
            path_params=[param[int]("messageId", message_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContentEditorMarkupResponse],
            error_mapper=get_editor_markup_error_mapper,
            request_options=request_options,
        )

    async def list_all_connections(
        self,
        *,
        filters_service: str | None = None,
        filters_externalid: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ConnectionsResponseListAllConnections, ListAllConnectionsErrorBody]:
        """List all existing connection resources.

        Args:
            filters_service: Filter by the external service name.
            filters_externalid: Filter by the external id associated with a connection.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/connections"),
            query_params=[
                param[str | None]("filters[service]", filters_service),
                param[str | None]("filters[externalid]", filters_externalid),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ConnectionsResponseListAllConnections],
            error_mapper=list_all_connections_error_mapper,
            request_options=request_options,
        )

    async def list_all_email_activities(
        self,
        *,
        filters_subscriberid: int | None = None,
        filters_deal_id: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ListAllEmailActivitiesErrorBody]:
        """Send a ``GET`` request.

        Args:
            filters_subscriberid: Set this parameter to return only email activities belonging to a given subscriber.
            filters_deal_id: Set this parameter to return only email activities belonging to a given deal.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/emailActivities"),
            query_params=[
                param[int | None]("filters[subscriberid]", filters_subscriberid),
                param[int | None]("filters[dealId]", filters_deal_id),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=list_all_email_activities_error_mapper,
            request_options=request_options,
        )

    async def list_all_whitelisted_domains(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PrismUrlWhitelistingsResponse, RawError]:
        """List of all whitelisted site tracking domains

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/prism/urlWhitelistings"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[PrismUrlWhitelistingsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_contact_activities(
        self,
        *,
        contact: int | None = None,
        after: Date | None = None,
        include: str | None = "activities to include",
        orders_tstamp: str | None = None,
        emails: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, ListContactActivitiesErrorBody]:
        """View your contact's recent activity. The activity is generated when a contact is retrieved via
        /api/3/contacts/[contactID]. This endpoint should be used after retrieving a contact to obtain the latest data.
        This is useful for searching for contacts that match certain criteria - such as being part of a certain list, or
        having a specific custom field value.

        Args:
            contact: Required Contact ID
            after: Filter for activities after a specific DateTime
            include: Activities to include: notes, notes.user, recipients, recipients.recipient, reference,
                reference.automation, reference.campaign, reference.campaign.campaignList,
                reference.campaign.campaignMessage, reference.campaignMessage, reference.contact, reference.contactList,
                reference.contactList.list, reference.deal, reference.deal.contact, reference.dealTasktype,
                reference.link, reference.list, reference.log, reference.log.campaign, reference.log.contact,
                reference.log.message, reference.message, reference.note, reference.sms, reference.sms.automation, user
            orders_tstamp: Order activities by tstamp
            emails: FALSE: Excludes email data fields under each activity. No specific connection to emails is mentioned
                in the JSON data.​ TRUE: Returns deal activities that include email data fields like "connection_email."
                Each deal activity specifies the addition of email connection information along with timestamps and
                relevant metadata.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/activities"),
            query_params=[
                param[int | None]("contact", contact),
                param[Date | None]("after", after),
                param[str | None]("include", include),
                param[str | None]("orders[tstamp]", orders_tstamp),
                param[bool | None]("emails", emails),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=list_contact_activities_error_mapper,
            request_options=request_options,
        )

    async def local_events(
        self,
        *,
        body: LocaleventRequest | LocaleventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], LocalEventsErrorBody]:
        """Published by TrackCmp. Creates an em_local_event row in production database.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/localevent"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LocaleventRequest | LocaleventRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=local_events_error_mapper,
            request_options=request_options,
        )

    async def personalization_tags(
        self,
        *,
        scope: str | None = None,
        campaign_id: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[StripoPersonalizationTagsResponse], PersonalizationTagsErrorBody]:
        """Send a ``GET`` request.

        Args:
            scope: (optional) Comma separated values:
                contacts,accounts,deals,customobjects,message,messageVariables,social,surveymonkey,dropbox,ecom
            campaign_id: (optional)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/stripo/personalizationTags"),
            query_params=[param[str | None]("scope", scope), param[int | None]("campaignId", campaign_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[list[StripoPersonalizationTagsResponse]],
            error_mapper=personalization_tags_error_mapper,
            request_options=request_options,
        )

    async def remove_domain_from_whitelist(
        self, *, domain_id: str = "", request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Remove a domain from the site tracking whitelist

        Args:
            domain_id: The id of the whitelisted domain. Can be retrieved using the GET /prism/urlWhitelistings endpoint
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/prism/urlWhitelistings/{domain_id}"),
            path_params=[param[str]("domain_id", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def retrieve_a_contacts_geo_ip_address(
        self, geo_address_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GeoIpsGeoAddressResponse, RetrieveAContactsGeoIpAddressErrorBody]:
        """Send a ``GET`` request.

        Args:
            geo_address_id: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/geoIps/{geoAddressID}/geoAddress"),
            path_params=[param[int]("geoAddressID", geo_address_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[GeoIpsGeoAddressResponse],
            error_mapper=retrieve_a_contacts_geo_ip_address_error_mapper,
            request_options=request_options,
        )

    async def set_config(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ConfigsResponse, SetConfigErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the config to edit
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/configs/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ConfigsResponse],
            error_mapper=set_config_error_mapper,
            request_options=request_options,
        )

    async def stripo_config(
        self, *, campaign_id: int | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StripoConfigResponse, StripoConfigErrorBody]:
        """Send a ``GET`` request.

        Args:
            campaign_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/stripo/config"),
            query_params=[param[int | None]("campaignId", campaign_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[StripoConfigResponse],
            error_mapper=stripo_config_error_mapper,
            request_options=request_options,
        )

    async def update_connection(
        self,
        id_: str,
        *,
        body: ConnectionsRequestUpdateConnection | ConnectionsRequestUpdateConnectionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ConnectionsResponseUpdateConnection, UpdateConnectionErrorBody]:
        """Update an existing connection resource.

        Args:
            id_: The id of the connection to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/connections/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectionsRequestUpdateConnection | ConnectionsRequestUpdateConnectionDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ConnectionsResponseUpdateConnection],
            error_mapper=update_connection_error_mapper,
            request_options=request_options,
        )

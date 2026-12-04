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
from ..errors.create_a_new_contact_error import CreateANewContactErrorBody, create_a_new_contact_error_mapper
from ..errors.create_a_secondary_contact_error import (
    CreateASecondaryContactErrorBody,
    create_a_secondary_contact_error_mapper,
)
from ..errors.create_contact_tag_error import CreateContactTagErrorBody, create_contact_tag_error_mapper
from ..errors.create_new_contactautomation_error import (
    CreateNewContactautomationErrorBody,
    create_new_contactautomation_error_mapper,
)
from ..errors.delete_a_contactautomation_error import (
    DeleteAContactautomationErrorBody,
    delete_a_contactautomation_error_mapper,
)
from ..errors.delete_a_secondary_contact_error import (
    DeleteASecondaryContactErrorBody,
    delete_a_secondary_contact_error_mapper,
)
from ..errors.delete_contact_error import DeleteContactErrorBody, delete_contact_error_mapper
from ..errors.get_contact_error import GetContactErrorBody, get_contact_error_mapper
from ..errors.list_all_contactautomations_for_contact_error import (
    ListAllContactautomationsForContactErrorBody,
    list_all_contactautomations_for_contact_error_mapper,
)
from ..errors.list_all_contacts_error import ListAllContactsErrorBody, list_all_contacts_error_mapper
from ..errors.list_all_secondary_contacts_error import (
    ListAllSecondaryContactsErrorBody,
    list_all_secondary_contacts_error_mapper,
)
from ..errors.remove_a_contacts_tag_error import RemoveAContactsTagErrorBody, remove_a_contacts_tag_error_mapper
from ..errors.retrieve_a_contactautomation_error import (
    RetrieveAContactautomationErrorBody,
    retrieve_a_contactautomation_error_mapper,
)
from ..errors.retrieve_a_contacts_score_value_error import (
    RetrieveAContactsScoreValueErrorBody,
    retrieve_a_contacts_score_value_error_mapper,
)
from ..errors.retrieve_a_secondary_contact_error import (
    RetrieveASecondaryContactErrorBody,
    retrieve_a_secondary_contact_error_mapper,
)
from ..errors.retrieve_contact_account_contacts_error import (
    RetrieveContactAccountContactsErrorBody,
    retrieve_contact_account_contacts_error_mapper,
)
from ..errors.retrieve_contact_automation_entry_counts_error import (
    RetrieveContactAutomationEntryCountsErrorBody,
    retrieve_contact_automation_entry_counts_error_mapper,
)
from ..errors.retrieve_contact_bounce_logs_error import (
    RetrieveContactBounceLogsErrorBody,
    retrieve_contact_bounce_logs_error_mapper,
)
from ..errors.retrieve_contact_data_error import RetrieveContactDataErrorBody, retrieve_contact_data_error_mapper
from ..errors.retrieve_contact_deals_error import RetrieveContactDealsErrorBody, retrieve_contact_deals_error_mapper
from ..errors.retrieve_contact_deals_list_error import (
    RetrieveContactDealsListErrorBody,
    retrieve_contact_deals_list_error_mapper,
)
from ..errors.retrieve_contact_field_values_error import (
    RetrieveContactFieldValuesErrorBody,
    retrieve_contact_field_values_error_mapper,
)
from ..errors.retrieve_contact_geo_ips_error import (
    RetrieveContactGeoIpsErrorBody,
    retrieve_contact_geo_ips_error_mapper,
)
from ..errors.retrieve_contact_goals_error import RetrieveContactGoalsErrorBody, retrieve_contact_goals_error_mapper
from ..errors.retrieve_contact_list_memberships_error import (
    RetrieveContactListMembershipsErrorBody,
    retrieve_contact_list_memberships_error_mapper,
)
from ..errors.retrieve_contact_logs_error import RetrieveContactLogsErrorBody, retrieve_contact_logs_error_mapper
from ..errors.retrieve_contact_notes_error import RetrieveContactNotesErrorBody, retrieve_contact_notes_error_mapper
from ..errors.retrieve_contact_organization_error import (
    RetrieveContactOrganizationErrorBody,
    retrieve_contact_organization_error_mapper,
)
from ..errors.retrieve_contact_plus_append_error import (
    RetrieveContactPlusAppendErrorBody,
    retrieve_contact_plus_append_error_mapper,
)
from ..errors.retrieve_contact_tracking_logs_error import (
    RetrieveContactTrackingLogsErrorBody,
    retrieve_contact_tracking_logs_error_mapper,
)
from ..errors.sync_a_contacts_data_error import SyncAContactsDataErrorBody, sync_a_contacts_data_error_mapper
from ..errors.update_a_contact_new_error import UpdateAContactNewErrorBody, update_a_contact_new_error_mapper
from ..errors.update_a_secondary_contact_error import (
    UpdateASecondaryContactErrorBody,
    update_a_secondary_contact_error_mapper,
)
from ..errors.update_list_status_for_contact_error import (
    UpdateListStatusForContactErrorBody,
    update_list_status_for_contact_error_mapper,
)
from ..models.contact_automations_request import ContactAutomationsRequest, ContactAutomationsRequestDict
from ..models.contact_automations_response import ContactAutomationsResponse
from ..models.contact_automations_response_list_all_contact_automations import (
    ContactAutomationsResponseListAllContactAutomations,
)
from ..models.contact_automations_response_retrieve_a_contactautomation import (
    ContactAutomationsResponseRetrieveAContactautomation,
)
from ..models.contact_deals_request import ContactDealsRequest, ContactDealsRequestDict
from ..models.contact_deals_request_update_a_secondary_contact import (
    ContactDealsRequestUpdateASecondaryContact,
    ContactDealsRequestUpdateASecondaryContactDict,
)
from ..models.contact_deals_response import ContactDealsResponse
from ..models.contact_deals_response_list_all_secondary_contacts import ContactDealsResponseListAllSecondaryContacts
from ..models.contact_deals_response_retrieve_a_secondary_contact import ContactDealsResponseRetrieveASecondaryContact
from ..models.contact_deals_response_update_a_secondary_contact_with_deals import (
    ContactDealsResponseUpdateASecondaryContactWithDeals,
)
from ..models.contact_lists_request import ContactListsRequest, ContactListsRequestDict
from ..models.contact_lists_response import ContactListsResponse
from ..models.contact_sync_request import ContactSyncRequest, ContactSyncRequestDict
from ..models.contact_sync_response import ContactSyncResponse
from ..models.contact_tags_request import ContactTagsRequest, ContactTagsRequestDict
from ..models.contact_tags_response import ContactTagsResponse
from ..models.contacts_account_contacts_response import ContactsAccountContactsResponse
from ..models.contacts_automation_entry_counts_response import ContactsAutomationEntryCountsResponse
from ..models.contacts_bounce_logs_response import ContactsBounceLogsResponse
from ..models.contacts_contact_automations_response import ContactsContactAutomationsResponse
from ..models.contacts_contact_data_response import ContactsContactDataResponse
from ..models.contacts_contact_deals_response import ContactsContactDealsResponse
from ..models.contacts_contact_goals_response import ContactsContactGoalsResponse
from ..models.contacts_contact_lists_response import ContactsContactListsResponse
from ..models.contacts_contact_logs_response import ContactsContactLogsResponse
from ..models.contacts_deals_response import ContactsDealsResponse
from ..models.contacts_field_values_response import ContactsFieldValuesResponse
from ..models.contacts_geo_ips_response import ContactsGeoIpsResponse
from ..models.contacts_notes_response import ContactsNotesResponse
from ..models.contacts_organization_response import ContactsOrganizationResponse
from ..models.contacts_plus_append_response import ContactsPlusAppendResponse
from ..models.contacts_request import ContactsRequest, ContactsRequestDict
from ..models.contacts_request_update_a_contact_new import (
    ContactsRequestUpdateAContactNew,
    ContactsRequestUpdateAContactNewDict,
)
from ..models.contacts_response import ContactsResponse
from ..models.contacts_response_get_contact import ContactsResponseGetContact
from ..models.contacts_response_update_a_contact_new import ContactsResponseUpdateAContactNew
from ..models.contacts_score_values_response import ContactsScoreValuesResponse
from ..models.contacts_tracking_logs_response import ContactsTrackingLogsResponse
from ..models.contacts_tracking_logs_response_get_contacts_tracking_logsevents import (
    ContactsTrackingLogsResponseGetContactsTrackingLogsevents,
)
from ..models.enums.force_query import ForceQuery, ForceQueryOrInt
from ..models.enums.orders_cdate import OrdersCdateOrStr
from ..models.enums.orders_email import OrdersEmailOrStr
from ..models.enums.orders_first_name import OrdersFirstNameOrStr
from ..models.enums.orders_id import OrdersIdOrStr
from ..models.enums.orders_last_name import OrdersLastNameOrStr
from ..models.enums.orders_name import OrdersNameOrStr
from ..models.enums.orders_score import OrdersScoreOrStr
from ..models.unions.contacts_response_list_all_contacts_one_of import ContactsResponseListAllContactsOneOf
from ..server.server import Server


class Contacts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContactsWithRawResponse(client, server, auth)

    def create_a_new_contact(
        self,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 404 422 ``error`` is ``Contacts404ErrorModel | Contacts422ErrorCreateANewContact | RawError``."""
        return unwrap(self._with_raw_response.create_a_new_contact(body=body, request_options=request_options))

    def create_a_secondary_contact(
        self,
        *,
        body: ContactDealsRequest | ContactDealsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactDealsResponse:
        """Create a new secondary contact for a deal

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``ContactDeals422ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.create_a_secondary_contact(body=body, request_options=request_options))

    def create_contact_tag(
        self,
        *,
        body: ContactTagsRequest | ContactTagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactTagsResponse:
        """Create a contact tag object

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 404 422 ``error`` is ``ContactTags404ErrorCreateContactTag | ContactTags422ErrorCreateContactTag |
                RawError``."""
        return unwrap(self._with_raw_response.create_contact_tag(body=body, request_options=request_options))

    def create_new_contactautomation(
        self,
        *,
        body: ContactAutomationsRequest | ContactAutomationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactAutomationsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 403 ``error`` is ``ContactAutomations403ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.create_new_contactautomation(body=body, request_options=request_options))

    def delete_a_contactautomation(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the contactAutomation to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``ContactAutomations403ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_contactautomation(id_, request_options=request_options))

    def delete_a_secondary_contact(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing secondary contact

        Args:
            id_: Secondary Contact's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactDeals404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_secondary_contact(id_, request_options=request_options))

    def delete_contact(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete an existing contact

        Args:
            id_: The contact id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Contacts404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_contact(id_, request_options=request_options))

    def get_contact(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsResponseGetContact:
        """Retrieve an existing contact

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Contacts404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.get_contact(id_, request_options=request_options))

    def get_contacts_tracking_logsevents(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsTrackingLogsResponseGetContactsTrackingLogsevents:
        """Get a log of events for a Contact

        Args:
            contact_id: The Contact's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_contacts_tracking_logsevents(contact_id, request_options=request_options)
        )

    def list_all_contact_automations(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactAutomationsResponseListAllContactAutomations:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_all_contact_automations(request_options=request_options))

    def list_all_contactautomations_for_contact(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsContactAutomationsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact to receive automations for
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsContactAutomations404ErrorListAllContactautomationsForContact |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_all_contactautomations_for_contact(id_, request_options=request_options)
        )

    def list_all_contacts(
        self,
        *,
        ids: str | None = None,
        email: str | None = None,
        email_like: str | None = None,
        exclude: int | None = None,
        formid: int | None = None,
        id_greater: int | None = None,
        id_less: int | None = None,
        listid: str | None = None,
        phone: str | None = None,
        organization: int | None = None,
        search: str | None = "null",
        segmentid: str | None = None,
        seriesid: int | None = None,
        status: int | None = -1,
        tagid: int | None = None,
        filters_created_before: Date | None = None,
        filters_created_after: Date | None = None,
        filters_updated_before: Date | None = None,
        filters_updated_after: Date | None = None,
        waitid: int | None = None,
        orders_id: OrdersIdOrStr | None = None,
        orders_cdate: OrdersCdateOrStr | None = None,
        orders_email: OrdersEmailOrStr | None = None,
        orders_first_name: OrdersFirstNameOrStr | None = None,
        orders_last_name: OrdersLastNameOrStr | None = None,
        orders_name: OrdersNameOrStr | None = None,
        orders_score: OrdersScoreOrStr | None = None,
        in_group_lists: str | None = None,
        force_query: ForceQueryOrInt | None = ForceQuery.VALUE_0,
        sort_id: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactsResponseListAllContactsOneOf:
        """Use this API endpoint to list all contacts, search contacts, or filter contacts by many criteria. For
        example, search for specific contacts by email, list, account.

        Args:
            ids: Filter contacts by ID. Can be repeated for multiple IDs. Example: ids[]=1&ids[]=2&ids[]=42
            email: Email address of the contact you want to get
            email_like: Filter contacts that contain the given value in the email address
            exclude: Exclude from the response the contact with the given ID
            formid: Filter contacts associated with the given form
            id_greater: Only include contacts with an ID greater than the given ID
            id_less: Only include contacts with an ID less than the given ID
            listid: Filter contacts associated with the given list
            phone: Filter contacts where the phone number starts with the given value
            organization: (Deprecated) Please use Account-Contact end points. Filter contacts associated with the given
                organization ID
            search: Filter contacts that match the given value in the contact names, organization, phone or email
            segmentid: Return only contacts that match a list segment. The first API call within 1 hour or an API call
                with the param ``forceQuery=1`` will kick off an new segment request. When the segment results are
                ready, subsequent API calls without the ``forceQuery`` param will return contacts that match the segment
                - timeout 1hr)
            seriesid: Filter contacts associated with the given automation
            status: See `available values <https://developers.activecampaign.com/reference/contact>`__
            tagid: Filter contacts associated with the given tag
            filters_created_before: Filter contacts that were created prior to this date
            filters_created_after: Filter contacts that were created after this date
            filters_updated_before: Filter contacts that were updated before this date
            filters_updated_after: Filter contacts that were updated after this date
            waitid: Filter by contacts in the wait queue of an automation block
            orders_id: Order contacts by unique ID
            orders_cdate: Order contacts by creation date
            orders_email: Order contacts by email
            orders_first_name: Order contacts by first name
            orders_last_name: Order contacts by last name
            orders_name: Order contacts by full name
            orders_score: Order contacts by score. Must be used in conjunction with the ``sortId`` parameter
            in_group_lists: Set this to "true" in order to return only contacts that the current user has permissions to
                see.
            force_query: If present and equal to 1, a new segment request is kicked off which will return an updated
                result set. Otherwise, a segmented API request with a consistent sorting will return the same results
                for 1 hour. Note that re-ordering the results will also cause an updated result set to be returned.
            sort_id: If sorting results by a score or custom field, this parameter holds the id of the score or custom
                field respectively
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_contacts(
                ids=ids,
                email=email,
                email_like=email_like,
                exclude=exclude,
                formid=formid,
                id_greater=id_greater,
                id_less=id_less,
                listid=listid,
                phone=phone,
                organization=organization,
                search=search,
                segmentid=segmentid,
                seriesid=seriesid,
                status=status,
                tagid=tagid,
                filters_created_before=filters_created_before,
                filters_created_after=filters_created_after,
                filters_updated_before=filters_updated_before,
                filters_updated_after=filters_updated_after,
                waitid=waitid,
                orders_id=orders_id,
                orders_cdate=orders_cdate,
                orders_email=orders_email,
                orders_first_name=orders_first_name,
                orders_last_name=orders_last_name,
                orders_name=orders_name,
                orders_score=orders_score,
                in_group_lists=in_group_lists,
                force_query=force_query,
                sort_id=sort_id,
                request_options=request_options,
            ),
        )

    def list_all_secondary_contacts(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactDealsResponseListAllSecondaryContacts:
        """Retrieve all secondary contacts

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.list_all_secondary_contacts(request_options=request_options))

    def remove_a_contacts_tag(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete a contact tag object

        Args:
            id_: The contactTag id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactTags404ErrorRemoveAContactsTagModel | RawError``."""
        return unwrap(self._with_raw_response.remove_a_contacts_tag(id_, request_options=request_options))

    def retrieve_a_contactautomation(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactAutomationsResponseRetrieveAContactautomation:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contactAutomation to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactAutomations404ErrorRetrieveAContactautomation | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_contactautomation(id_, request_options=request_options))

    def retrieve_a_contacts_score_value(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsScoreValuesResponse:
        """Send a ``GET`` request.

        Args:
            id_: id of the Contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsScoreValues404ErrorRetrieveAContactsScoreValue | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_contacts_score_value(id_, request_options=request_options))

    def retrieve_a_secondary_contact(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactDealsResponseRetrieveASecondaryContact:
        """Retrieve an existing secondary contact

        Args:
            id_: Secondary Contact's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactDeals404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_secondary_contact(id_, request_options=request_options))

    def retrieve_contact_account_contacts(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsAccountContactsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsAccountContacts404ErrorRetrieveContactAccountContacts | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_account_contacts(id_, request_options=request_options))

    def retrieve_contact_automation_entry_counts(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsAutomationEntryCountsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsAutomationEntryCounts404ErrorRetrieveContactAutomationEntryCounts |
                RawError``."""
        return unwrap(
            self._with_raw_response.retrieve_contact_automation_entry_counts(id_, request_options=request_options)
        )

    def retrieve_contact_bounce_logs(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsBounceLogsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsBounceLogs404ErrorRetrieveContactBounceLogs | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_bounce_logs(id_, request_options=request_options))

    def retrieve_contact_data(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsContactDataResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsContactData404ErrorRetrieveContactData | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_data(id_, request_options=request_options))

    def retrieve_contact_deals(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsDealsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsDeals404ErrorRetrieveContactDeals | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_deals(id_, request_options=request_options))

    def retrieve_contact_deals_list(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsContactDealsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsContactDeals404ErrorRetrieveContactDealsList | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_deals_list(id_, request_options=request_options))

    def retrieve_contact_field_values(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsFieldValuesResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsFieldValues404ErrorRetrieveContactFieldValues | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_field_values(id_, request_options=request_options))

    def retrieve_contact_geo_ips(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsGeoIpsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsGeoIps404ErrorRetrieveContactGeoIps | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_geo_ips(id_, request_options=request_options))

    def retrieve_contact_goals(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsContactGoalsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsContactGoals404ErrorRetrieveContactGoals | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_goals(id_, request_options=request_options))

    def retrieve_contact_list_memberships(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsContactListsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsContactLists404ErrorRetrieveContactListMemberships | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_list_memberships(id_, request_options=request_options))

    def retrieve_contact_logs(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsContactLogsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsContactLogs404ErrorRetrieveContactLogs | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_logs(id_, request_options=request_options))

    def retrieve_contact_notes(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsNotesResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsNotes404ErrorRetrieveContactNotes | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_notes(id_, request_options=request_options))

    def retrieve_contact_organization(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsOrganizationResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsOrganization404ErrorRetrieveContactOrganization | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_organization(id_, request_options=request_options))

    def retrieve_contact_plus_append(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsPlusAppendResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsPlusAppend404ErrorRetrieveContactPlusAppend | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_plus_append(id_, request_options=request_options))

    def retrieve_contact_tracking_logs(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ContactsTrackingLogsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsTrackingLogs404ErrorRetrieveContactTrackingLogs | RawError``."""
        return unwrap(self._with_raw_response.retrieve_contact_tracking_logs(id_, request_options=request_options))

    def sync_a_contacts_data(
        self,
        *,
        body: ContactSyncRequest | ContactSyncRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactSyncResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.sync_a_contacts_data(body=body, request_options=request_options))

    def update_a_contact_new(
        self,
        id_: int,
        *,
        body: ContactsRequestUpdateAContactNew | ContactsRequestUpdateAContactNewDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactsResponseUpdateAContactNew:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the contact to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Contacts404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.update_a_contact_new(id_, body=body, request_options=request_options))

    def update_a_secondary_contact(
        self,
        id_: int,
        *,
        body: ContactDealsRequestUpdateASecondaryContact | ContactDealsRequestUpdateASecondaryContactDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactDealsResponseUpdateASecondaryContactWithDeals:
        """Update an existing secondary contact

        Args:
            id_: Secondary Contact's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 422 ``error`` is ``ContactDeals404ErrorModel | ContactDeals422ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.update_a_secondary_contact(id_, body=body, request_options=request_options)
        )

    def update_list_status_for_contact(
        self,
        *,
        body: ContactListsRequest | ContactListsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContactListsResponse:
        """Subscribe a contact to a list or unsubscribe a contact from a list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.update_list_status_for_contact(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ContactsWithRawResponse:
        return self._with_raw_response


class AsyncContacts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContactsWithRawResponse(client, server, auth)

    async def create_a_new_contact(
        self,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 404 422 ``error`` is ``Contacts404ErrorModel | Contacts422ErrorCreateANewContact | RawError``."""
        return unwrap(await self._with_raw_response.create_a_new_contact(body=body, request_options=request_options))

    async def create_a_secondary_contact(
        self,
        *,
        body: ContactDealsRequest | ContactDealsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactDealsResponse:
        """Create a new secondary contact for a deal

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``ContactDeals422ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.create_a_secondary_contact(body=body, request_options=request_options)
        )

    async def create_contact_tag(
        self,
        *,
        body: ContactTagsRequest | ContactTagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactTagsResponse:
        """Create a contact tag object

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 404 422 ``error`` is ``ContactTags404ErrorCreateContactTag | ContactTags422ErrorCreateContactTag |
                RawError``."""
        return unwrap(await self._with_raw_response.create_contact_tag(body=body, request_options=request_options))

    async def create_new_contactautomation(
        self,
        *,
        body: ContactAutomationsRequest | ContactAutomationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactAutomationsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 403 ``error`` is ``ContactAutomations403ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.create_new_contactautomation(body=body, request_options=request_options)
        )

    async def delete_a_contactautomation(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the contactAutomation to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``ContactAutomations403ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_contactautomation(id_, request_options=request_options))

    async def delete_a_secondary_contact(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing secondary contact

        Args:
            id_: Secondary Contact's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactDeals404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_secondary_contact(id_, request_options=request_options))

    async def delete_contact(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing contact

        Args:
            id_: The contact id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Contacts404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_contact(id_, request_options=request_options))

    async def get_contact(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsResponseGetContact:
        """Retrieve an existing contact

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Contacts404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.get_contact(id_, request_options=request_options))

    async def get_contacts_tracking_logsevents(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsTrackingLogsResponseGetContactsTrackingLogsevents:
        """Get a log of events for a Contact

        Args:
            contact_id: The Contact's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_contacts_tracking_logsevents(contact_id, request_options=request_options)
        )

    async def list_all_contact_automations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactAutomationsResponseListAllContactAutomations:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_all_contact_automations(request_options=request_options))

    async def list_all_contactautomations_for_contact(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsContactAutomationsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact to receive automations for
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsContactAutomations404ErrorListAllContactautomationsForContact |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_contactautomations_for_contact(id_, request_options=request_options)
        )

    async def list_all_contacts(
        self,
        *,
        ids: str | None = None,
        email: str | None = None,
        email_like: str | None = None,
        exclude: int | None = None,
        formid: int | None = None,
        id_greater: int | None = None,
        id_less: int | None = None,
        listid: str | None = None,
        phone: str | None = None,
        organization: int | None = None,
        search: str | None = "null",
        segmentid: str | None = None,
        seriesid: int | None = None,
        status: int | None = -1,
        tagid: int | None = None,
        filters_created_before: Date | None = None,
        filters_created_after: Date | None = None,
        filters_updated_before: Date | None = None,
        filters_updated_after: Date | None = None,
        waitid: int | None = None,
        orders_id: OrdersIdOrStr | None = None,
        orders_cdate: OrdersCdateOrStr | None = None,
        orders_email: OrdersEmailOrStr | None = None,
        orders_first_name: OrdersFirstNameOrStr | None = None,
        orders_last_name: OrdersLastNameOrStr | None = None,
        orders_name: OrdersNameOrStr | None = None,
        orders_score: OrdersScoreOrStr | None = None,
        in_group_lists: str | None = None,
        force_query: ForceQueryOrInt | None = ForceQuery.VALUE_0,
        sort_id: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactsResponseListAllContactsOneOf:
        """Use this API endpoint to list all contacts, search contacts, or filter contacts by many criteria. For
        example, search for specific contacts by email, list, account.

        Args:
            ids: Filter contacts by ID. Can be repeated for multiple IDs. Example: ids[]=1&ids[]=2&ids[]=42
            email: Email address of the contact you want to get
            email_like: Filter contacts that contain the given value in the email address
            exclude: Exclude from the response the contact with the given ID
            formid: Filter contacts associated with the given form
            id_greater: Only include contacts with an ID greater than the given ID
            id_less: Only include contacts with an ID less than the given ID
            listid: Filter contacts associated with the given list
            phone: Filter contacts where the phone number starts with the given value
            organization: (Deprecated) Please use Account-Contact end points. Filter contacts associated with the given
                organization ID
            search: Filter contacts that match the given value in the contact names, organization, phone or email
            segmentid: Return only contacts that match a list segment. The first API call within 1 hour or an API call
                with the param ``forceQuery=1`` will kick off an new segment request. When the segment results are
                ready, subsequent API calls without the ``forceQuery`` param will return contacts that match the segment
                - timeout 1hr)
            seriesid: Filter contacts associated with the given automation
            status: See `available values <https://developers.activecampaign.com/reference/contact>`__
            tagid: Filter contacts associated with the given tag
            filters_created_before: Filter contacts that were created prior to this date
            filters_created_after: Filter contacts that were created after this date
            filters_updated_before: Filter contacts that were updated before this date
            filters_updated_after: Filter contacts that were updated after this date
            waitid: Filter by contacts in the wait queue of an automation block
            orders_id: Order contacts by unique ID
            orders_cdate: Order contacts by creation date
            orders_email: Order contacts by email
            orders_first_name: Order contacts by first name
            orders_last_name: Order contacts by last name
            orders_name: Order contacts by full name
            orders_score: Order contacts by score. Must be used in conjunction with the ``sortId`` parameter
            in_group_lists: Set this to "true" in order to return only contacts that the current user has permissions to
                see.
            force_query: If present and equal to 1, a new segment request is kicked off which will return an updated
                result set. Otherwise, a segmented API request with a consistent sorting will return the same results
                for 1 hour. Note that re-ordering the results will also cause an updated result set to be returned.
            sort_id: If sorting results by a score or custom field, this parameter holds the id of the score or custom
                field respectively
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_contacts(
                ids=ids,
                email=email,
                email_like=email_like,
                exclude=exclude,
                formid=formid,
                id_greater=id_greater,
                id_less=id_less,
                listid=listid,
                phone=phone,
                organization=organization,
                search=search,
                segmentid=segmentid,
                seriesid=seriesid,
                status=status,
                tagid=tagid,
                filters_created_before=filters_created_before,
                filters_created_after=filters_created_after,
                filters_updated_before=filters_updated_before,
                filters_updated_after=filters_updated_after,
                waitid=waitid,
                orders_id=orders_id,
                orders_cdate=orders_cdate,
                orders_email=orders_email,
                orders_first_name=orders_first_name,
                orders_last_name=orders_last_name,
                orders_name=orders_name,
                orders_score=orders_score,
                in_group_lists=in_group_lists,
                force_query=force_query,
                sort_id=sort_id,
                request_options=request_options,
            ),
        )

    async def list_all_secondary_contacts(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactDealsResponseListAllSecondaryContacts:
        """Retrieve all secondary contacts

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.list_all_secondary_contacts(request_options=request_options))

    async def remove_a_contacts_tag(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete a contact tag object

        Args:
            id_: The contactTag id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactTags404ErrorRemoveAContactsTagModel | RawError``."""
        return unwrap(await self._with_raw_response.remove_a_contacts_tag(id_, request_options=request_options))

    async def retrieve_a_contactautomation(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactAutomationsResponseRetrieveAContactautomation:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contactAutomation to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactAutomations404ErrorRetrieveAContactautomation | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_contactautomation(id_, request_options=request_options))

    async def retrieve_a_contacts_score_value(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsScoreValuesResponse:
        """Send a ``GET`` request.

        Args:
            id_: id of the Contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsScoreValues404ErrorRetrieveAContactsScoreValue | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_a_contacts_score_value(id_, request_options=request_options)
        )

    async def retrieve_a_secondary_contact(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactDealsResponseRetrieveASecondaryContact:
        """Retrieve an existing secondary contact

        Args:
            id_: Secondary Contact's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactDeals404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_secondary_contact(id_, request_options=request_options))

    async def retrieve_contact_account_contacts(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsAccountContactsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsAccountContacts404ErrorRetrieveContactAccountContacts | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_contact_account_contacts(id_, request_options=request_options)
        )

    async def retrieve_contact_automation_entry_counts(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsAutomationEntryCountsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsAutomationEntryCounts404ErrorRetrieveContactAutomationEntryCounts |
                RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_contact_automation_entry_counts(id_, request_options=request_options)
        )

    async def retrieve_contact_bounce_logs(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsBounceLogsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsBounceLogs404ErrorRetrieveContactBounceLogs | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_contact_bounce_logs(id_, request_options=request_options))

    async def retrieve_contact_data(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsContactDataResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsContactData404ErrorRetrieveContactData | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_contact_data(id_, request_options=request_options))

    async def retrieve_contact_deals(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsDealsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsDeals404ErrorRetrieveContactDeals | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_contact_deals(id_, request_options=request_options))

    async def retrieve_contact_deals_list(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsContactDealsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsContactDeals404ErrorRetrieveContactDealsList | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_contact_deals_list(id_, request_options=request_options))

    async def retrieve_contact_field_values(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsFieldValuesResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsFieldValues404ErrorRetrieveContactFieldValues | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_contact_field_values(id_, request_options=request_options))

    async def retrieve_contact_geo_ips(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsGeoIpsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsGeoIps404ErrorRetrieveContactGeoIps | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_contact_geo_ips(id_, request_options=request_options))

    async def retrieve_contact_goals(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsContactGoalsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsContactGoals404ErrorRetrieveContactGoals | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_contact_goals(id_, request_options=request_options))

    async def retrieve_contact_list_memberships(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsContactListsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsContactLists404ErrorRetrieveContactListMemberships | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_contact_list_memberships(id_, request_options=request_options)
        )

    async def retrieve_contact_logs(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsContactLogsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsContactLogs404ErrorRetrieveContactLogs | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_contact_logs(id_, request_options=request_options))

    async def retrieve_contact_notes(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsNotesResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsNotes404ErrorRetrieveContactNotes | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_contact_notes(id_, request_options=request_options))

    async def retrieve_contact_organization(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsOrganizationResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsOrganization404ErrorRetrieveContactOrganization | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_contact_organization(id_, request_options=request_options))

    async def retrieve_contact_plus_append(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsPlusAppendResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsPlusAppend404ErrorRetrieveContactPlusAppend | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_contact_plus_append(id_, request_options=request_options))

    async def retrieve_contact_tracking_logs(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ContactsTrackingLogsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ContactsTrackingLogs404ErrorRetrieveContactTrackingLogs | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_contact_tracking_logs(id_, request_options=request_options)
        )

    async def sync_a_contacts_data(
        self,
        *,
        body: ContactSyncRequest | ContactSyncRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactSyncResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.sync_a_contacts_data(body=body, request_options=request_options))

    async def update_a_contact_new(
        self,
        id_: int,
        *,
        body: ContactsRequestUpdateAContactNew | ContactsRequestUpdateAContactNewDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactsResponseUpdateAContactNew:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the contact to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Contacts404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_contact_new(id_, body=body, request_options=request_options)
        )

    async def update_a_secondary_contact(
        self,
        id_: int,
        *,
        body: ContactDealsRequestUpdateASecondaryContact | ContactDealsRequestUpdateASecondaryContactDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactDealsResponseUpdateASecondaryContactWithDeals:
        """Update an existing secondary contact

        Args:
            id_: Secondary Contact's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 422 ``error`` is ``ContactDeals404ErrorModel | ContactDeals422ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_secondary_contact(id_, body=body, request_options=request_options)
        )

    async def update_list_status_for_contact(
        self,
        *,
        body: ContactListsRequest | ContactListsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContactListsResponse:
        """Subscribe a contact to a list or unsubscribe a contact from a list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.update_list_status_for_contact(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncContactsWithRawResponse:
        return self._with_raw_response


class ContactsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_a_new_contact(
        self,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactsResponse, CreateANewContactErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contacts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactsRequest | ContactsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsResponse],
            error_mapper=create_a_new_contact_error_mapper,
            request_options=request_options,
        )

    def create_a_secondary_contact(
        self,
        *,
        body: ContactDealsRequest | ContactDealsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactDealsResponse, CreateASecondaryContactErrorBody]:
        """Create a new secondary contact for a deal

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contactDeals"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactDealsRequest | ContactDealsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactDealsResponse],
            error_mapper=create_a_secondary_contact_error_mapper,
            request_options=request_options,
        )

    def create_contact_tag(
        self,
        *,
        body: ContactTagsRequest | ContactTagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactTagsResponse, CreateContactTagErrorBody]:
        """Create a contact tag object

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contactTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactTagsRequest | ContactTagsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactTagsResponse],
            error_mapper=create_contact_tag_error_mapper,
            request_options=request_options,
        )

    def create_new_contactautomation(
        self,
        *,
        body: ContactAutomationsRequest | ContactAutomationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactAutomationsResponse, CreateNewContactautomationErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contactAutomations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactAutomationsRequest | ContactAutomationsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactAutomationsResponse],
            error_mapper=create_new_contactautomation_error_mapper,
            request_options=request_options,
        )

    def delete_a_contactautomation(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAContactautomationErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the contactAutomation to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contactAutomations/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_a_contactautomation_error_mapper,
            request_options=request_options,
        )

    def delete_a_secondary_contact(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteASecondaryContactErrorBody]:
        """Delete an existing secondary contact

        Args:
            id_: Secondary Contact's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contactDeals/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_a_secondary_contact_error_mapper,
            request_options=request_options,
        )

    def delete_contact(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteContactErrorBody]:
        """Delete an existing contact

        Args:
            id_: The contact id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contacts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_contact_error_mapper,
            request_options=request_options,
        )

    def get_contact(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsResponseGetContact, GetContactErrorBody]:
        """Retrieve an existing contact

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsResponseGetContact],
            error_mapper=get_contact_error_mapper,
            request_options=request_options,
        )

    def get_contacts_tracking_logsevents(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsTrackingLogsResponseGetContactsTrackingLogsevents, RawError]:
        """Get a log of events for a Contact

        Args:
            contact_id: The Contact's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{contactId}/trackingLogs"),
            path_params=[param[str]("contactId", contact_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsTrackingLogsResponseGetContactsTrackingLogsevents],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_all_contact_automations(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactAutomationsResponseListAllContactAutomations, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contactAutomations"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactAutomationsResponseListAllContactAutomations],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_all_contactautomations_for_contact(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsContactAutomationsResponse, ListAllContactautomationsForContactErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact to receive automations for
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/contactAutomations"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsContactAutomationsResponse],
            error_mapper=list_all_contactautomations_for_contact_error_mapper,
            request_options=request_options,
        )

    def list_all_contacts(
        self,
        *,
        ids: str | None = None,
        email: str | None = None,
        email_like: str | None = None,
        exclude: int | None = None,
        formid: int | None = None,
        id_greater: int | None = None,
        id_less: int | None = None,
        listid: str | None = None,
        phone: str | None = None,
        organization: int | None = None,
        search: str | None = "null",
        segmentid: str | None = None,
        seriesid: int | None = None,
        status: int | None = -1,
        tagid: int | None = None,
        filters_created_before: Date | None = None,
        filters_created_after: Date | None = None,
        filters_updated_before: Date | None = None,
        filters_updated_after: Date | None = None,
        waitid: int | None = None,
        orders_id: OrdersIdOrStr | None = None,
        orders_cdate: OrdersCdateOrStr | None = None,
        orders_email: OrdersEmailOrStr | None = None,
        orders_first_name: OrdersFirstNameOrStr | None = None,
        orders_last_name: OrdersLastNameOrStr | None = None,
        orders_name: OrdersNameOrStr | None = None,
        orders_score: OrdersScoreOrStr | None = None,
        in_group_lists: str | None = None,
        force_query: ForceQueryOrInt | None = ForceQuery.VALUE_0,
        sort_id: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactsResponseListAllContactsOneOf, ListAllContactsErrorBody]:
        """Use this API endpoint to list all contacts, search contacts, or filter contacts by many criteria. For
        example, search for specific contacts by email, list, account.

        Args:
            ids: Filter contacts by ID. Can be repeated for multiple IDs. Example: ids[]=1&ids[]=2&ids[]=42
            email: Email address of the contact you want to get
            email_like: Filter contacts that contain the given value in the email address
            exclude: Exclude from the response the contact with the given ID
            formid: Filter contacts associated with the given form
            id_greater: Only include contacts with an ID greater than the given ID
            id_less: Only include contacts with an ID less than the given ID
            listid: Filter contacts associated with the given list
            phone: Filter contacts where the phone number starts with the given value
            organization: (Deprecated) Please use Account-Contact end points. Filter contacts associated with the given
                organization ID
            search: Filter contacts that match the given value in the contact names, organization, phone or email
            segmentid: Return only contacts that match a list segment. The first API call within 1 hour or an API call
                with the param ``forceQuery=1`` will kick off an new segment request. When the segment results are
                ready, subsequent API calls without the ``forceQuery`` param will return contacts that match the segment
                - timeout 1hr)
            seriesid: Filter contacts associated with the given automation
            status: See `available values <https://developers.activecampaign.com/reference/contact>`__
            tagid: Filter contacts associated with the given tag
            filters_created_before: Filter contacts that were created prior to this date
            filters_created_after: Filter contacts that were created after this date
            filters_updated_before: Filter contacts that were updated before this date
            filters_updated_after: Filter contacts that were updated after this date
            waitid: Filter by contacts in the wait queue of an automation block
            orders_id: Order contacts by unique ID
            orders_cdate: Order contacts by creation date
            orders_email: Order contacts by email
            orders_first_name: Order contacts by first name
            orders_last_name: Order contacts by last name
            orders_name: Order contacts by full name
            orders_score: Order contacts by score. Must be used in conjunction with the ``sortId`` parameter
            in_group_lists: Set this to "true" in order to return only contacts that the current user has permissions to
                see.
            force_query: If present and equal to 1, a new segment request is kicked off which will return an updated
                result set. Otherwise, a segmented API request with a consistent sorting will return the same results
                for 1 hour. Note that re-ordering the results will also cause an updated result set to be returned.
            sort_id: If sorting results by a score or custom field, this parameter holds the id of the score or custom
                field respectively
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts"),
            query_params=[
                param[str | None]("ids", ids),
                param[str | None]("email", email),
                param[str | None]("email_like", email_like),
                param[int | None]("exclude", exclude),
                param[int | None]("formid", formid),
                param[int | None]("id_greater", id_greater),
                param[int | None]("id_less", id_less),
                param[str | None]("listid", listid),
                param[str | None]("phone", phone),
                param[int | None]("organization", organization),
                param[str | None]("search", search),
                param[str | None]("segmentid", segmentid),
                param[int | None]("seriesid", seriesid),
                param[int | None]("status", status),
                param[int | None]("tagid", tagid),
                param[Date | None]("filters[created_before]", filters_created_before),
                param[Date | None]("filters[created_after]", filters_created_after),
                param[Date | None]("filters[updated_before]", filters_updated_before),
                param[Date | None]("filters[updated_after]", filters_updated_after),
                param[int | None]("waitid", waitid),
                param[OrdersIdOrStr | None]("orders[id]", orders_id),
                param[OrdersCdateOrStr | None]("orders[cdate]", orders_cdate),
                param[OrdersEmailOrStr | None]("orders[email]", orders_email),
                param[OrdersFirstNameOrStr | None]("orders[first_name]", orders_first_name),
                param[OrdersLastNameOrStr | None]("orders[last_name]", orders_last_name),
                param[OrdersNameOrStr | None]("orders[name]", orders_name),
                param[OrdersScoreOrStr | None]("orders[score]", orders_score),
                param[str | None]("in_group_lists", in_group_lists),
                param[ForceQueryOrInt | None]("forceQuery", force_query),
                param[float | None]("sortId", sort_id),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsResponseListAllContactsOneOf],
            error_mapper=list_all_contacts_error_mapper,
            request_options=request_options,
        )

    def list_all_secondary_contacts(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactDealsResponseListAllSecondaryContacts, ListAllSecondaryContactsErrorBody]:
        """Retrieve all secondary contacts

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contactDeals"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactDealsResponseListAllSecondaryContacts],
            error_mapper=list_all_secondary_contacts_error_mapper,
            request_options=request_options,
        )

    def remove_a_contacts_tag(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RemoveAContactsTagErrorBody]:
        """Delete a contact tag object

        Args:
            id_: The contactTag id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contactTags/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=remove_a_contacts_tag_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_contactautomation(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactAutomationsResponseRetrieveAContactautomation, RetrieveAContactautomationErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contactAutomation to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contactAutomations/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactAutomationsResponseRetrieveAContactautomation],
            error_mapper=retrieve_a_contactautomation_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_contacts_score_value(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsScoreValuesResponse, RetrieveAContactsScoreValueErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: id of the Contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/scoreValues"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsScoreValuesResponse],
            error_mapper=retrieve_a_contacts_score_value_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_secondary_contact(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactDealsResponseRetrieveASecondaryContact, RetrieveASecondaryContactErrorBody]:
        """Retrieve an existing secondary contact

        Args:
            id_: Secondary Contact's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contactDeals/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactDealsResponseRetrieveASecondaryContact],
            error_mapper=retrieve_a_secondary_contact_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_account_contacts(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsAccountContactsResponse, RetrieveContactAccountContactsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/accountContacts"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsAccountContactsResponse],
            error_mapper=retrieve_contact_account_contacts_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_automation_entry_counts(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsAutomationEntryCountsResponse, RetrieveContactAutomationEntryCountsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/automationEntryCounts"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsAutomationEntryCountsResponse],
            error_mapper=retrieve_contact_automation_entry_counts_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_bounce_logs(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsBounceLogsResponse, RetrieveContactBounceLogsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/bounceLogs"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsBounceLogsResponse],
            error_mapper=retrieve_contact_bounce_logs_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_data(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsContactDataResponse, RetrieveContactDataErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/contactData"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsContactDataResponse],
            error_mapper=retrieve_contact_data_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_deals(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsDealsResponse, RetrieveContactDealsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/deals"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsDealsResponse],
            error_mapper=retrieve_contact_deals_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_deals_list(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsContactDealsResponse, RetrieveContactDealsListErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/contactDeals"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsContactDealsResponse],
            error_mapper=retrieve_contact_deals_list_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_field_values(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsFieldValuesResponse, RetrieveContactFieldValuesErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/fieldValues"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsFieldValuesResponse],
            error_mapper=retrieve_contact_field_values_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_geo_ips(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsGeoIpsResponse, RetrieveContactGeoIpsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/geoIps"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsGeoIpsResponse],
            error_mapper=retrieve_contact_geo_ips_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_goals(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsContactGoalsResponse, RetrieveContactGoalsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/contactGoals"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsContactGoalsResponse],
            error_mapper=retrieve_contact_goals_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_list_memberships(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsContactListsResponse, RetrieveContactListMembershipsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/contactLists"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsContactListsResponse],
            error_mapper=retrieve_contact_list_memberships_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_logs(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsContactLogsResponse, RetrieveContactLogsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/contactLogs"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsContactLogsResponse],
            error_mapper=retrieve_contact_logs_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_notes(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsNotesResponse, RetrieveContactNotesErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/notes"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsNotesResponse],
            error_mapper=retrieve_contact_notes_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_organization(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsOrganizationResponse, RetrieveContactOrganizationErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/organization"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsOrganizationResponse],
            error_mapper=retrieve_contact_organization_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_plus_append(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsPlusAppendResponse, RetrieveContactPlusAppendErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/plusAppend"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsPlusAppendResponse],
            error_mapper=retrieve_contact_plus_append_error_mapper,
            request_options=request_options,
        )

    def retrieve_contact_tracking_logs(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsTrackingLogsResponse, RetrieveContactTrackingLogsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/trackingLogs"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsTrackingLogsResponse],
            error_mapper=retrieve_contact_tracking_logs_error_mapper,
            request_options=request_options,
        )

    def sync_a_contacts_data(
        self,
        *,
        body: ContactSyncRequest | ContactSyncRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactSyncResponse, SyncAContactsDataErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/sync"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactSyncRequest | ContactSyncRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactSyncResponse],
            error_mapper=sync_a_contacts_data_error_mapper,
            request_options=request_options,
        )

    def update_a_contact_new(
        self,
        id_: int,
        *,
        body: ContactsRequestUpdateAContactNew | ContactsRequestUpdateAContactNewDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactsResponseUpdateAContactNew, UpdateAContactNewErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the contact to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contacts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactsRequestUpdateAContactNew | ContactsRequestUpdateAContactNewDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactsResponseUpdateAContactNew],
            error_mapper=update_a_contact_new_error_mapper,
            request_options=request_options,
        )

    def update_a_secondary_contact(
        self,
        id_: int,
        *,
        body: ContactDealsRequestUpdateASecondaryContact | ContactDealsRequestUpdateASecondaryContactDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactDealsResponseUpdateASecondaryContactWithDeals, UpdateASecondaryContactErrorBody]:
        """Update an existing secondary contact

        Args:
            id_: Secondary Contact's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contactDeals/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactDealsRequestUpdateASecondaryContact | ContactDealsRequestUpdateASecondaryContactDict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactDealsResponseUpdateASecondaryContactWithDeals],
            error_mapper=update_a_secondary_contact_error_mapper,
            request_options=request_options,
        )

    def update_list_status_for_contact(
        self,
        *,
        body: ContactListsRequest | ContactListsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactListsResponse, UpdateListStatusForContactErrorBody]:
        """Subscribe a contact to a list or unsubscribe a contact from a list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contactLists"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactListsRequest | ContactListsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ContactListsResponse],
            error_mapper=update_list_status_for_contact_error_mapper,
            request_options=request_options,
        )


class AsyncContactsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_a_new_contact(
        self,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactsResponse, CreateANewContactErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contacts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactsRequest | ContactsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsResponse],
            error_mapper=create_a_new_contact_error_mapper,
            request_options=request_options,
        )

    async def create_a_secondary_contact(
        self,
        *,
        body: ContactDealsRequest | ContactDealsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactDealsResponse, CreateASecondaryContactErrorBody]:
        """Create a new secondary contact for a deal

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contactDeals"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactDealsRequest | ContactDealsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactDealsResponse],
            error_mapper=create_a_secondary_contact_error_mapper,
            request_options=request_options,
        )

    async def create_contact_tag(
        self,
        *,
        body: ContactTagsRequest | ContactTagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactTagsResponse, CreateContactTagErrorBody]:
        """Create a contact tag object

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contactTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactTagsRequest | ContactTagsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactTagsResponse],
            error_mapper=create_contact_tag_error_mapper,
            request_options=request_options,
        )

    async def create_new_contactautomation(
        self,
        *,
        body: ContactAutomationsRequest | ContactAutomationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactAutomationsResponse, CreateNewContactautomationErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contactAutomations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactAutomationsRequest | ContactAutomationsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactAutomationsResponse],
            error_mapper=create_new_contactautomation_error_mapper,
            request_options=request_options,
        )

    async def delete_a_contactautomation(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAContactautomationErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the contactAutomation to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contactAutomations/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_a_contactautomation_error_mapper,
            request_options=request_options,
        )

    async def delete_a_secondary_contact(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteASecondaryContactErrorBody]:
        """Delete an existing secondary contact

        Args:
            id_: Secondary Contact's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contactDeals/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_a_secondary_contact_error_mapper,
            request_options=request_options,
        )

    async def delete_contact(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteContactErrorBody]:
        """Delete an existing contact

        Args:
            id_: The contact id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contacts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_contact_error_mapper,
            request_options=request_options,
        )

    async def get_contact(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsResponseGetContact, GetContactErrorBody]:
        """Retrieve an existing contact

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsResponseGetContact],
            error_mapper=get_contact_error_mapper,
            request_options=request_options,
        )

    async def get_contacts_tracking_logsevents(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsTrackingLogsResponseGetContactsTrackingLogsevents, RawError]:
        """Get a log of events for a Contact

        Args:
            contact_id: The Contact's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{contactId}/trackingLogs"),
            path_params=[param[str]("contactId", contact_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsTrackingLogsResponseGetContactsTrackingLogsevents],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_all_contact_automations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactAutomationsResponseListAllContactAutomations, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contactAutomations"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactAutomationsResponseListAllContactAutomations],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_all_contactautomations_for_contact(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsContactAutomationsResponse, ListAllContactautomationsForContactErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact to receive automations for
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/contactAutomations"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsContactAutomationsResponse],
            error_mapper=list_all_contactautomations_for_contact_error_mapper,
            request_options=request_options,
        )

    async def list_all_contacts(
        self,
        *,
        ids: str | None = None,
        email: str | None = None,
        email_like: str | None = None,
        exclude: int | None = None,
        formid: int | None = None,
        id_greater: int | None = None,
        id_less: int | None = None,
        listid: str | None = None,
        phone: str | None = None,
        organization: int | None = None,
        search: str | None = "null",
        segmentid: str | None = None,
        seriesid: int | None = None,
        status: int | None = -1,
        tagid: int | None = None,
        filters_created_before: Date | None = None,
        filters_created_after: Date | None = None,
        filters_updated_before: Date | None = None,
        filters_updated_after: Date | None = None,
        waitid: int | None = None,
        orders_id: OrdersIdOrStr | None = None,
        orders_cdate: OrdersCdateOrStr | None = None,
        orders_email: OrdersEmailOrStr | None = None,
        orders_first_name: OrdersFirstNameOrStr | None = None,
        orders_last_name: OrdersLastNameOrStr | None = None,
        orders_name: OrdersNameOrStr | None = None,
        orders_score: OrdersScoreOrStr | None = None,
        in_group_lists: str | None = None,
        force_query: ForceQueryOrInt | None = ForceQuery.VALUE_0,
        sort_id: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactsResponseListAllContactsOneOf, ListAllContactsErrorBody]:
        """Use this API endpoint to list all contacts, search contacts, or filter contacts by many criteria. For
        example, search for specific contacts by email, list, account.

        Args:
            ids: Filter contacts by ID. Can be repeated for multiple IDs. Example: ids[]=1&ids[]=2&ids[]=42
            email: Email address of the contact you want to get
            email_like: Filter contacts that contain the given value in the email address
            exclude: Exclude from the response the contact with the given ID
            formid: Filter contacts associated with the given form
            id_greater: Only include contacts with an ID greater than the given ID
            id_less: Only include contacts with an ID less than the given ID
            listid: Filter contacts associated with the given list
            phone: Filter contacts where the phone number starts with the given value
            organization: (Deprecated) Please use Account-Contact end points. Filter contacts associated with the given
                organization ID
            search: Filter contacts that match the given value in the contact names, organization, phone or email
            segmentid: Return only contacts that match a list segment. The first API call within 1 hour or an API call
                with the param ``forceQuery=1`` will kick off an new segment request. When the segment results are
                ready, subsequent API calls without the ``forceQuery`` param will return contacts that match the segment
                - timeout 1hr)
            seriesid: Filter contacts associated with the given automation
            status: See `available values <https://developers.activecampaign.com/reference/contact>`__
            tagid: Filter contacts associated with the given tag
            filters_created_before: Filter contacts that were created prior to this date
            filters_created_after: Filter contacts that were created after this date
            filters_updated_before: Filter contacts that were updated before this date
            filters_updated_after: Filter contacts that were updated after this date
            waitid: Filter by contacts in the wait queue of an automation block
            orders_id: Order contacts by unique ID
            orders_cdate: Order contacts by creation date
            orders_email: Order contacts by email
            orders_first_name: Order contacts by first name
            orders_last_name: Order contacts by last name
            orders_name: Order contacts by full name
            orders_score: Order contacts by score. Must be used in conjunction with the ``sortId`` parameter
            in_group_lists: Set this to "true" in order to return only contacts that the current user has permissions to
                see.
            force_query: If present and equal to 1, a new segment request is kicked off which will return an updated
                result set. Otherwise, a segmented API request with a consistent sorting will return the same results
                for 1 hour. Note that re-ordering the results will also cause an updated result set to be returned.
            sort_id: If sorting results by a score or custom field, this parameter holds the id of the score or custom
                field respectively
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts"),
            query_params=[
                param[str | None]("ids", ids),
                param[str | None]("email", email),
                param[str | None]("email_like", email_like),
                param[int | None]("exclude", exclude),
                param[int | None]("formid", formid),
                param[int | None]("id_greater", id_greater),
                param[int | None]("id_less", id_less),
                param[str | None]("listid", listid),
                param[str | None]("phone", phone),
                param[int | None]("organization", organization),
                param[str | None]("search", search),
                param[str | None]("segmentid", segmentid),
                param[int | None]("seriesid", seriesid),
                param[int | None]("status", status),
                param[int | None]("tagid", tagid),
                param[Date | None]("filters[created_before]", filters_created_before),
                param[Date | None]("filters[created_after]", filters_created_after),
                param[Date | None]("filters[updated_before]", filters_updated_before),
                param[Date | None]("filters[updated_after]", filters_updated_after),
                param[int | None]("waitid", waitid),
                param[OrdersIdOrStr | None]("orders[id]", orders_id),
                param[OrdersCdateOrStr | None]("orders[cdate]", orders_cdate),
                param[OrdersEmailOrStr | None]("orders[email]", orders_email),
                param[OrdersFirstNameOrStr | None]("orders[first_name]", orders_first_name),
                param[OrdersLastNameOrStr | None]("orders[last_name]", orders_last_name),
                param[OrdersNameOrStr | None]("orders[name]", orders_name),
                param[OrdersScoreOrStr | None]("orders[score]", orders_score),
                param[str | None]("in_group_lists", in_group_lists),
                param[ForceQueryOrInt | None]("forceQuery", force_query),
                param[float | None]("sortId", sort_id),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsResponseListAllContactsOneOf],
            error_mapper=list_all_contacts_error_mapper,
            request_options=request_options,
        )

    async def list_all_secondary_contacts(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactDealsResponseListAllSecondaryContacts, ListAllSecondaryContactsErrorBody]:
        """Retrieve all secondary contacts

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contactDeals"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactDealsResponseListAllSecondaryContacts],
            error_mapper=list_all_secondary_contacts_error_mapper,
            request_options=request_options,
        )

    async def remove_a_contacts_tag(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RemoveAContactsTagErrorBody]:
        """Delete a contact tag object

        Args:
            id_: The contactTag id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contactTags/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=remove_a_contacts_tag_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_contactautomation(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactAutomationsResponseRetrieveAContactautomation, RetrieveAContactautomationErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contactAutomation to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contactAutomations/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactAutomationsResponseRetrieveAContactautomation],
            error_mapper=retrieve_a_contactautomation_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_contacts_score_value(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsScoreValuesResponse, RetrieveAContactsScoreValueErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: id of the Contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/scoreValues"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsScoreValuesResponse],
            error_mapper=retrieve_a_contacts_score_value_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_secondary_contact(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactDealsResponseRetrieveASecondaryContact, RetrieveASecondaryContactErrorBody]:
        """Retrieve an existing secondary contact

        Args:
            id_: Secondary Contact's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contactDeals/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactDealsResponseRetrieveASecondaryContact],
            error_mapper=retrieve_a_secondary_contact_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_account_contacts(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsAccountContactsResponse, RetrieveContactAccountContactsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/accountContacts"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsAccountContactsResponse],
            error_mapper=retrieve_contact_account_contacts_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_automation_entry_counts(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsAutomationEntryCountsResponse, RetrieveContactAutomationEntryCountsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/automationEntryCounts"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsAutomationEntryCountsResponse],
            error_mapper=retrieve_contact_automation_entry_counts_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_bounce_logs(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsBounceLogsResponse, RetrieveContactBounceLogsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/bounceLogs"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsBounceLogsResponse],
            error_mapper=retrieve_contact_bounce_logs_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_data(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsContactDataResponse, RetrieveContactDataErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/contactData"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsContactDataResponse],
            error_mapper=retrieve_contact_data_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_deals(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsDealsResponse, RetrieveContactDealsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/deals"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsDealsResponse],
            error_mapper=retrieve_contact_deals_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_deals_list(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsContactDealsResponse, RetrieveContactDealsListErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/contactDeals"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsContactDealsResponse],
            error_mapper=retrieve_contact_deals_list_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_field_values(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsFieldValuesResponse, RetrieveContactFieldValuesErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/fieldValues"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsFieldValuesResponse],
            error_mapper=retrieve_contact_field_values_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_geo_ips(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsGeoIpsResponse, RetrieveContactGeoIpsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/geoIps"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsGeoIpsResponse],
            error_mapper=retrieve_contact_geo_ips_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_goals(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsContactGoalsResponse, RetrieveContactGoalsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/contactGoals"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsContactGoalsResponse],
            error_mapper=retrieve_contact_goals_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_list_memberships(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsContactListsResponse, RetrieveContactListMembershipsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/contactLists"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsContactListsResponse],
            error_mapper=retrieve_contact_list_memberships_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_logs(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsContactLogsResponse, RetrieveContactLogsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/contactLogs"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsContactLogsResponse],
            error_mapper=retrieve_contact_logs_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_notes(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsNotesResponse, RetrieveContactNotesErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/notes"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsNotesResponse],
            error_mapper=retrieve_contact_notes_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_organization(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsOrganizationResponse, RetrieveContactOrganizationErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/organization"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsOrganizationResponse],
            error_mapper=retrieve_contact_organization_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_plus_append(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsPlusAppendResponse, RetrieveContactPlusAppendErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/plusAppend"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsPlusAppendResponse],
            error_mapper=retrieve_contact_plus_append_error_mapper,
            request_options=request_options,
        )

    async def retrieve_contact_tracking_logs(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ContactsTrackingLogsResponse, RetrieveContactTrackingLogsErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{id}/trackingLogs"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsTrackingLogsResponse],
            error_mapper=retrieve_contact_tracking_logs_error_mapper,
            request_options=request_options,
        )

    async def sync_a_contacts_data(
        self,
        *,
        body: ContactSyncRequest | ContactSyncRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactSyncResponse, SyncAContactsDataErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/sync"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactSyncRequest | ContactSyncRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactSyncResponse],
            error_mapper=sync_a_contacts_data_error_mapper,
            request_options=request_options,
        )

    async def update_a_contact_new(
        self,
        id_: int,
        *,
        body: ContactsRequestUpdateAContactNew | ContactsRequestUpdateAContactNewDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactsResponseUpdateAContactNew, UpdateAContactNewErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the contact to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contacts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactsRequestUpdateAContactNew | ContactsRequestUpdateAContactNewDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactsResponseUpdateAContactNew],
            error_mapper=update_a_contact_new_error_mapper,
            request_options=request_options,
        )

    async def update_a_secondary_contact(
        self,
        id_: int,
        *,
        body: ContactDealsRequestUpdateASecondaryContact | ContactDealsRequestUpdateASecondaryContactDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactDealsResponseUpdateASecondaryContactWithDeals, UpdateASecondaryContactErrorBody]:
        """Update an existing secondary contact

        Args:
            id_: Secondary Contact's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contactDeals/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactDealsRequestUpdateASecondaryContact | ContactDealsRequestUpdateASecondaryContactDict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactDealsResponseUpdateASecondaryContactWithDeals],
            error_mapper=update_a_secondary_contact_error_mapper,
            request_options=request_options,
        )

    async def update_list_status_for_contact(
        self,
        *,
        body: ContactListsRequest | ContactListsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContactListsResponse, UpdateListStatusForContactErrorBody]:
        """Subscribe a contact to a list or unsubscribe a contact from a list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contactLists"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactListsRequest | ContactListsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ContactListsResponse],
            error_mapper=update_list_status_for_contact_error_mapper,
            request_options=request_options,
        )

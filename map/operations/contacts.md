<!-- Generated file — do not edit; regenerated with the SDK. -->

# Contacts — operations

Accessor: `client.contacts` · Source: `activecampaign/apis/contacts.py` · 36 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contacts.create_a_new_contact

- **Route**: `POST /contacts`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_new_contact(*, body: ContactsRequest | ContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ContactsResponse`
- **Returns (raw)**: `ApiResult[ContactsResponse, CreateANewContactErrorBody]`
- **Error**: `CreateANewContactErrorBody` — **Case A (typed)**
- **Error arms**: `Contacts404ErrorModel` [404] · `Contacts422ErrorCreateANewContact` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsRequest` | `activecampaign/models/contacts_request.py` |
| `ContactsRequestDict` | `activecampaign/models/contacts_request.py` |
| `ContactsResponse` | `activecampaign/models/contacts_response.py` |
| `CreateANewContactErrorBody` | `activecampaign/errors/create_a_new_contact_error.py` |
| `Contacts404ErrorModel` | `activecampaign/models/contacts404_error_model.py` |
| `Contacts422ErrorCreateANewContact` | `activecampaign/models/contacts422_error_create_a_new_contact.py` |

### client.contacts.create_a_secondary_contact

- **Route**: `POST /contactDeals`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_secondary_contact(*, body: ContactDealsRequest | ContactDealsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ContactDealsResponse`
- **Returns (raw)**: `ApiResult[ContactDealsResponse, CreateASecondaryContactErrorBody]`
- **Error**: `CreateASecondaryContactErrorBody` — **Case A (typed)**
- **Error arms**: `ContactDeals422ErrorModel` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactDealsRequest` | `activecampaign/models/contact_deals_request.py` |
| `ContactDealsRequestDict` | `activecampaign/models/contact_deals_request.py` |
| `ContactDealsResponse` | `activecampaign/models/contact_deals_response.py` |
| `CreateASecondaryContactErrorBody` | `activecampaign/errors/create_a_secondary_contact_error.py` |
| `ContactDeals422ErrorModel` | `activecampaign/models/contact_deals422_error_model.py` |

### client.contacts.create_contact_tag

- **Route**: `POST /contactTags`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_contact_tag(*, body: ContactTagsRequest | ContactTagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ContactTagsResponse`
- **Returns (raw)**: `ApiResult[ContactTagsResponse, CreateContactTagErrorBody]`
- **Error**: `CreateContactTagErrorBody` — **Case A (typed)**
- **Error arms**: `ContactTags404ErrorCreateContactTag` [404] · `ContactTags422ErrorCreateContactTag` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactTagsRequest` | `activecampaign/models/contact_tags_request.py` |
| `ContactTagsRequestDict` | `activecampaign/models/contact_tags_request.py` |
| `ContactTagsResponse` | `activecampaign/models/contact_tags_response.py` |
| `CreateContactTagErrorBody` | `activecampaign/errors/create_contact_tag_error.py` |
| `ContactTags404ErrorCreateContactTag` | `activecampaign/models/contact_tags404_error_create_contact_tag.py` |
| `ContactTags422ErrorCreateContactTag` | `activecampaign/models/contact_tags422_error_create_contact_tag.py` |

### client.contacts.create_new_contactautomation

- **Route**: `POST /contactAutomations`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_new_contactautomation(*, body: ContactAutomationsRequest | ContactAutomationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ContactAutomationsResponse`
- **Returns (raw)**: `ApiResult[ContactAutomationsResponse, CreateNewContactautomationErrorBody]`
- **Error**: `CreateNewContactautomationErrorBody` — **Case A (typed)**
- **Error arms**: `ContactAutomations403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactAutomationsRequest` | `activecampaign/models/contact_automations_request.py` |
| `ContactAutomationsRequestDict` | `activecampaign/models/contact_automations_request.py` |
| `ContactAutomationsResponse` | `activecampaign/models/contact_automations_response.py` |
| `CreateNewContactautomationErrorBody` | `activecampaign/errors/create_new_contactautomation_error.py` |
| `ContactAutomations403ErrorModel` | `activecampaign/models/contact_automations403_error_model.py` |

### client.contacts.delete_a_contactautomation

- **Route**: `DELETE /contactAutomations/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_contactautomation(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAContactautomationErrorBody]`
- **Error**: `DeleteAContactautomationErrorBody` — **Case A (typed)**
- **Error arms**: `ContactAutomations403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAContactautomationErrorBody` | `activecampaign/errors/delete_a_contactautomation_error.py` |
| `ContactAutomations403ErrorModel` | `activecampaign/models/contact_automations403_error_model.py` |

### client.contacts.delete_a_secondary_contact

- **Route**: `DELETE /contactDeals/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_secondary_contact(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteASecondaryContactErrorBody]`
- **Error**: `DeleteASecondaryContactErrorBody` — **Case A (typed)**
- **Error arms**: `ContactDeals404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteASecondaryContactErrorBody` | `activecampaign/errors/delete_a_secondary_contact_error.py` |
| `ContactDeals404ErrorModel` | `activecampaign/models/contact_deals404_error_model.py` |

### client.contacts.delete_contact

- **Route**: `DELETE /contacts/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_contact(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteContactErrorBody]`
- **Error**: `DeleteContactErrorBody` — **Case A (typed)**
- **Error arms**: `Contacts404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteContactErrorBody` | `activecampaign/errors/delete_contact_error.py` |
| `Contacts404ErrorModel` | `activecampaign/models/contacts404_error_model.py` |

### client.contacts.get_contact

- **Route**: `GET /contacts/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_contact(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsResponseGetContact`
- **Returns (raw)**: `ApiResult[ContactsResponseGetContact, GetContactErrorBody]`
- **Error**: `GetContactErrorBody` — **Case A (typed)**
- **Error arms**: `Contacts404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsResponseGetContact` | `activecampaign/models/contacts_response_get_contact.py` |
| `GetContactErrorBody` | `activecampaign/errors/get_contact_error.py` |
| `Contacts404ErrorModel` | `activecampaign/models/contacts404_error_model.py` |

### client.contacts.get_contacts_tracking_logsevents

- **Route**: `GET /contacts/{contactId}/trackingLogs`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_contacts_tracking_logsevents(contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId`
- **Returns (parsed)**: `ContactsTrackingLogsResponseGetContactsTrackingLogsevents`
- **Returns (raw)**: `ApiResult[ContactsTrackingLogsResponseGetContactsTrackingLogsevents, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ContactsTrackingLogsResponseGetContactsTrackingLogsevents` | `activecampaign/models/contacts_tracking_logs_response_get_contacts_tracking_logsevents.py` |

### client.contacts.list_all_contact_automations

- **Route**: `GET /contactAutomations`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_contact_automations(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ContactAutomationsResponseListAllContactAutomations`
- **Returns (raw)**: `ApiResult[ContactAutomationsResponseListAllContactAutomations, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ContactAutomationsResponseListAllContactAutomations` | `activecampaign/models/contact_automations_response_list_all_contact_automations.py` |

### client.contacts.list_all_contactautomations_for_contact

- **Route**: `GET /contacts/{id}/contactAutomations`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_contactautomations_for_contact(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsContactAutomationsResponse`
- **Returns (raw)**: `ApiResult[ContactsContactAutomationsResponse, ListAllContactautomationsForContactErrorBody]`
- **Error**: `ListAllContactautomationsForContactErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsContactAutomations404ErrorListAllContactautomationsForContact` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsContactAutomationsResponse` | `activecampaign/models/contacts_contact_automations_response.py` |
| `ListAllContactautomationsForContactErrorBody` | `activecampaign/errors/list_all_contactautomations_for_contact_error.py` |
| `ContactsContactAutomations404ErrorListAllContactautomationsForContact` | `activecampaign/models/contacts_contact_automations404_error_list_all_contactautomations_for_contact.py` |

### client.contacts.list_all_contacts

- **Route**: `GET /contacts`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_contacts(*, ids: str | None = None, email: str | None = None, email_like: str | None = None, exclude: int | None = None, formid: int | None = None, id_greater: int | None = None, id_less: int | None = None, listid: str | None = None, phone: str | None = None, organization: int | None = None, search: str | None = "null", segmentid: str | None = None, seriesid: int | None = None, status: int | None = -1, tagid: int | None = None, filters_created_before: Date | None = None, filters_created_after: Date | None = None, filters_updated_before: Date | None = None, filters_updated_after: Date | None = None, waitid: int | None = None, orders_id: OrdersIdOrStr | None = None, orders_cdate: OrdersCdateOrStr | None = None, orders_email: OrdersEmailOrStr | None = None, orders_first_name: OrdersFirstNameOrStr | None = None, orders_last_name: OrdersLastNameOrStr | None = None, orders_name: OrdersNameOrStr | None = None, orders_score: OrdersScoreOrStr | None = None, in_group_lists: str | None = None, force_query: ForceQueryOrInt | None = ForceQuery.VALUE_0, sort_id: float | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `ids` — query · `email` — query · `email_like` — query · `exclude` — query · `formid` — query · `id_greater` — query · `id_less` — query · `listid` — query · `phone` — query · `organization` — query · `search` — query · `segmentid` — query · `seriesid` — query · `status` — query · `tagid` — query · `filters_created_before` — query `filters[created_before]` · `filters_created_after` — query `filters[created_after]` · `filters_updated_before` — query `filters[updated_before]` · `filters_updated_after` — query `filters[updated_after]` · `waitid` — query · `orders_id` — query `orders[id]` · `orders_cdate` — query `orders[cdate]` · `orders_email` — query `orders[email]` · `orders_first_name` — query `orders[first_name]` · `orders_last_name` — query `orders[last_name]` · `orders_name` — query `orders[name]` · `orders_score` — query `orders[score]` · `in_group_lists` — query · `force_query` — query `forceQuery` · `sort_id` — query `sortId`
- **Returns (parsed)**: `ContactsResponseListAllContactsOneOf`
- **Returns (raw)**: `ApiResult[ContactsResponseListAllContactsOneOf, ListAllContactsErrorBody]`
- **Error**: `ListAllContactsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrdersIdOrStr` | `activecampaign/models/enums/orders_id.py` |
| `OrdersCdateOrStr` | `activecampaign/models/enums/orders_cdate.py` |
| `OrdersEmailOrStr` | `activecampaign/models/enums/orders_email.py` |
| `OrdersFirstNameOrStr` | `activecampaign/models/enums/orders_first_name.py` |
| `OrdersLastNameOrStr` | `activecampaign/models/enums/orders_last_name.py` |
| `OrdersNameOrStr` | `activecampaign/models/enums/orders_name.py` |
| `OrdersScoreOrStr` | `activecampaign/models/enums/orders_score.py` |
| `ForceQueryOrInt` | `activecampaign/models/enums/force_query.py` |
| `ContactsResponseListAllContactsOneOf` | `activecampaign/models/unions/contacts_response_list_all_contacts_one_of.py` |
| `ListAllContactsErrorBody` | `activecampaign/errors/list_all_contacts_error.py` |

### client.contacts.list_all_secondary_contacts

- **Route**: `GET /contactDeals`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_secondary_contacts(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ContactDealsResponseListAllSecondaryContacts`
- **Returns (raw)**: `ApiResult[ContactDealsResponseListAllSecondaryContacts, ListAllSecondaryContactsErrorBody]`
- **Error**: `ListAllSecondaryContactsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactDealsResponseListAllSecondaryContacts` | `activecampaign/models/contact_deals_response_list_all_secondary_contacts.py` |
| `ListAllSecondaryContactsErrorBody` | `activecampaign/errors/list_all_secondary_contacts_error.py` |

### client.contacts.remove_a_contacts_tag

- **Route**: `DELETE /contactTags/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def remove_a_contacts_tag(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RemoveAContactsTagErrorBody]`
- **Error**: `RemoveAContactsTagErrorBody` — **Case A (typed)**
- **Error arms**: `ContactTags404ErrorRemoveAContactsTagModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RemoveAContactsTagErrorBody` | `activecampaign/errors/remove_a_contacts_tag_error.py` |
| `ContactTags404ErrorRemoveAContactsTagModel` | `activecampaign/models/contact_tags404_error_remove_a_contacts_tag_model.py` |

### client.contacts.retrieve_a_contactautomation

- **Route**: `GET /contactAutomations/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_contactautomation(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactAutomationsResponseRetrieveAContactautomation`
- **Returns (raw)**: `ApiResult[ContactAutomationsResponseRetrieveAContactautomation, RetrieveAContactautomationErrorBody]`
- **Error**: `RetrieveAContactautomationErrorBody` — **Case A (typed)**
- **Error arms**: `ContactAutomations404ErrorRetrieveAContactautomation` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactAutomationsResponseRetrieveAContactautomation` | `activecampaign/models/contact_automations_response_retrieve_a_contactautomation.py` |
| `RetrieveAContactautomationErrorBody` | `activecampaign/errors/retrieve_a_contactautomation_error.py` |
| `ContactAutomations404ErrorRetrieveAContactautomation` | `activecampaign/models/contact_automations404_error_retrieve_a_contactautomation.py` |

### client.contacts.retrieve_a_contacts_score_value

- **Route**: `GET /contacts/{id}/scoreValues`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_contacts_score_value(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsScoreValuesResponse`
- **Returns (raw)**: `ApiResult[ContactsScoreValuesResponse, RetrieveAContactsScoreValueErrorBody]`
- **Error**: `RetrieveAContactsScoreValueErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsScoreValues404ErrorRetrieveAContactsScoreValue` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsScoreValuesResponse` | `activecampaign/models/contacts_score_values_response.py` |
| `RetrieveAContactsScoreValueErrorBody` | `activecampaign/errors/retrieve_a_contacts_score_value_error.py` |
| `ContactsScoreValues404ErrorRetrieveAContactsScoreValue` | `activecampaign/models/contacts_score_values404_error_retrieve_a_contacts_score_value.py` |

### client.contacts.retrieve_a_secondary_contact

- **Route**: `GET /contactDeals/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_secondary_contact(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactDealsResponseRetrieveASecondaryContact`
- **Returns (raw)**: `ApiResult[ContactDealsResponseRetrieveASecondaryContact, RetrieveASecondaryContactErrorBody]`
- **Error**: `RetrieveASecondaryContactErrorBody` — **Case A (typed)**
- **Error arms**: `ContactDeals404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactDealsResponseRetrieveASecondaryContact` | `activecampaign/models/contact_deals_response_retrieve_a_secondary_contact.py` |
| `RetrieveASecondaryContactErrorBody` | `activecampaign/errors/retrieve_a_secondary_contact_error.py` |
| `ContactDeals404ErrorModel` | `activecampaign/models/contact_deals404_error_model.py` |

### client.contacts.retrieve_contact_account_contacts

- **Route**: `GET /contacts/{id}/accountContacts`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_account_contacts(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsAccountContactsResponse`
- **Returns (raw)**: `ApiResult[ContactsAccountContactsResponse, RetrieveContactAccountContactsErrorBody]`
- **Error**: `RetrieveContactAccountContactsErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsAccountContacts404ErrorRetrieveContactAccountContacts` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsAccountContactsResponse` | `activecampaign/models/contacts_account_contacts_response.py` |
| `RetrieveContactAccountContactsErrorBody` | `activecampaign/errors/retrieve_contact_account_contacts_error.py` |
| `ContactsAccountContacts404ErrorRetrieveContactAccountContacts` | `activecampaign/models/contacts_account_contacts404_error_retrieve_contact_account_contacts.py` |

### client.contacts.retrieve_contact_automation_entry_counts

- **Route**: `GET /contacts/{id}/automationEntryCounts`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_automation_entry_counts(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsAutomationEntryCountsResponse`
- **Returns (raw)**: `ApiResult[ContactsAutomationEntryCountsResponse, RetrieveContactAutomationEntryCountsErrorBody]`
- **Error**: `RetrieveContactAutomationEntryCountsErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsAutomationEntryCounts404ErrorRetrieveContactAutomationEntryCounts` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsAutomationEntryCountsResponse` | `activecampaign/models/contacts_automation_entry_counts_response.py` |
| `RetrieveContactAutomationEntryCountsErrorBody` | `activecampaign/errors/retrieve_contact_automation_entry_counts_error.py` |
| `ContactsAutomationEntryCounts404ErrorRetrieveContactAutomationEntryCounts` | `activecampaign/models/contacts_automation_entry_counts404_error_retrieve_contact_automation_entry_counts.py` |

### client.contacts.retrieve_contact_bounce_logs

- **Route**: `GET /contacts/{id}/bounceLogs`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_bounce_logs(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsBounceLogsResponse`
- **Returns (raw)**: `ApiResult[ContactsBounceLogsResponse, RetrieveContactBounceLogsErrorBody]`
- **Error**: `RetrieveContactBounceLogsErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsBounceLogs404ErrorRetrieveContactBounceLogs` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsBounceLogsResponse` | `activecampaign/models/contacts_bounce_logs_response.py` |
| `RetrieveContactBounceLogsErrorBody` | `activecampaign/errors/retrieve_contact_bounce_logs_error.py` |
| `ContactsBounceLogs404ErrorRetrieveContactBounceLogs` | `activecampaign/models/contacts_bounce_logs404_error_retrieve_contact_bounce_logs.py` |

### client.contacts.retrieve_contact_data

- **Route**: `GET /contacts/{id}/contactData`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_data(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsContactDataResponse`
- **Returns (raw)**: `ApiResult[ContactsContactDataResponse, RetrieveContactDataErrorBody]`
- **Error**: `RetrieveContactDataErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsContactData404ErrorRetrieveContactData` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsContactDataResponse` | `activecampaign/models/contacts_contact_data_response.py` |
| `RetrieveContactDataErrorBody` | `activecampaign/errors/retrieve_contact_data_error.py` |
| `ContactsContactData404ErrorRetrieveContactData` | `activecampaign/models/contacts_contact_data404_error_retrieve_contact_data.py` |

### client.contacts.retrieve_contact_deals

- **Route**: `GET /contacts/{id}/deals`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_deals(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsDealsResponse`
- **Returns (raw)**: `ApiResult[ContactsDealsResponse, RetrieveContactDealsErrorBody]`
- **Error**: `RetrieveContactDealsErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsDeals404ErrorRetrieveContactDeals` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsDealsResponse` | `activecampaign/models/contacts_deals_response.py` |
| `RetrieveContactDealsErrorBody` | `activecampaign/errors/retrieve_contact_deals_error.py` |
| `ContactsDeals404ErrorRetrieveContactDeals` | `activecampaign/models/contacts_deals404_error_retrieve_contact_deals.py` |

### client.contacts.retrieve_contact_deals_list

- **Route**: `GET /contacts/{id}/contactDeals`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_deals_list(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsContactDealsResponse`
- **Returns (raw)**: `ApiResult[ContactsContactDealsResponse, RetrieveContactDealsListErrorBody]`
- **Error**: `RetrieveContactDealsListErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsContactDeals404ErrorRetrieveContactDealsList` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsContactDealsResponse` | `activecampaign/models/contacts_contact_deals_response.py` |
| `RetrieveContactDealsListErrorBody` | `activecampaign/errors/retrieve_contact_deals_list_error.py` |
| `ContactsContactDeals404ErrorRetrieveContactDealsList` | `activecampaign/models/contacts_contact_deals404_error_retrieve_contact_deals_list.py` |

### client.contacts.retrieve_contact_field_values

- **Route**: `GET /contacts/{id}/fieldValues`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_field_values(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsFieldValuesResponse`
- **Returns (raw)**: `ApiResult[ContactsFieldValuesResponse, RetrieveContactFieldValuesErrorBody]`
- **Error**: `RetrieveContactFieldValuesErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsFieldValues404ErrorRetrieveContactFieldValues` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsFieldValuesResponse` | `activecampaign/models/contacts_field_values_response.py` |
| `RetrieveContactFieldValuesErrorBody` | `activecampaign/errors/retrieve_contact_field_values_error.py` |
| `ContactsFieldValues404ErrorRetrieveContactFieldValues` | `activecampaign/models/contacts_field_values404_error_retrieve_contact_field_values.py` |

### client.contacts.retrieve_contact_geo_ips

- **Route**: `GET /contacts/{id}/geoIps`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_geo_ips(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsGeoIpsResponse`
- **Returns (raw)**: `ApiResult[ContactsGeoIpsResponse, RetrieveContactGeoIpsErrorBody]`
- **Error**: `RetrieveContactGeoIpsErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsGeoIps404ErrorRetrieveContactGeoIps` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsGeoIpsResponse` | `activecampaign/models/contacts_geo_ips_response.py` |
| `RetrieveContactGeoIpsErrorBody` | `activecampaign/errors/retrieve_contact_geo_ips_error.py` |
| `ContactsGeoIps404ErrorRetrieveContactGeoIps` | `activecampaign/models/contacts_geo_ips404_error_retrieve_contact_geo_ips.py` |

### client.contacts.retrieve_contact_goals

- **Route**: `GET /contacts/{id}/contactGoals`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_goals(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsContactGoalsResponse`
- **Returns (raw)**: `ApiResult[ContactsContactGoalsResponse, RetrieveContactGoalsErrorBody]`
- **Error**: `RetrieveContactGoalsErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsContactGoals404ErrorRetrieveContactGoals` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsContactGoalsResponse` | `activecampaign/models/contacts_contact_goals_response.py` |
| `RetrieveContactGoalsErrorBody` | `activecampaign/errors/retrieve_contact_goals_error.py` |
| `ContactsContactGoals404ErrorRetrieveContactGoals` | `activecampaign/models/contacts_contact_goals404_error_retrieve_contact_goals.py` |

### client.contacts.retrieve_contact_list_memberships

- **Route**: `GET /contacts/{id}/contactLists`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_list_memberships(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsContactListsResponse`
- **Returns (raw)**: `ApiResult[ContactsContactListsResponse, RetrieveContactListMembershipsErrorBody]`
- **Error**: `RetrieveContactListMembershipsErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsContactLists404ErrorRetrieveContactListMemberships` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsContactListsResponse` | `activecampaign/models/contacts_contact_lists_response.py` |
| `RetrieveContactListMembershipsErrorBody` | `activecampaign/errors/retrieve_contact_list_memberships_error.py` |
| `ContactsContactLists404ErrorRetrieveContactListMemberships` | `activecampaign/models/contacts_contact_lists404_error_retrieve_contact_list_memberships.py` |

### client.contacts.retrieve_contact_logs

- **Route**: `GET /contacts/{id}/contactLogs`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_logs(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsContactLogsResponse`
- **Returns (raw)**: `ApiResult[ContactsContactLogsResponse, RetrieveContactLogsErrorBody]`
- **Error**: `RetrieveContactLogsErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsContactLogs404ErrorRetrieveContactLogs` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsContactLogsResponse` | `activecampaign/models/contacts_contact_logs_response.py` |
| `RetrieveContactLogsErrorBody` | `activecampaign/errors/retrieve_contact_logs_error.py` |
| `ContactsContactLogs404ErrorRetrieveContactLogs` | `activecampaign/models/contacts_contact_logs404_error_retrieve_contact_logs.py` |

### client.contacts.retrieve_contact_notes

- **Route**: `GET /contacts/{id}/notes`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_notes(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsNotesResponse`
- **Returns (raw)**: `ApiResult[ContactsNotesResponse, RetrieveContactNotesErrorBody]`
- **Error**: `RetrieveContactNotesErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsNotes404ErrorRetrieveContactNotes` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsNotesResponse` | `activecampaign/models/contacts_notes_response.py` |
| `RetrieveContactNotesErrorBody` | `activecampaign/errors/retrieve_contact_notes_error.py` |
| `ContactsNotes404ErrorRetrieveContactNotes` | `activecampaign/models/contacts_notes404_error_retrieve_contact_notes.py` |

### client.contacts.retrieve_contact_organization

- **Route**: `GET /contacts/{id}/organization`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_organization(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsOrganizationResponse`
- **Returns (raw)**: `ApiResult[ContactsOrganizationResponse, RetrieveContactOrganizationErrorBody]`
- **Error**: `RetrieveContactOrganizationErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsOrganization404ErrorRetrieveContactOrganization` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsOrganizationResponse` | `activecampaign/models/contacts_organization_response.py` |
| `RetrieveContactOrganizationErrorBody` | `activecampaign/errors/retrieve_contact_organization_error.py` |
| `ContactsOrganization404ErrorRetrieveContactOrganization` | `activecampaign/models/contacts_organization404_error_retrieve_contact_organization.py` |

### client.contacts.retrieve_contact_plus_append

- **Route**: `GET /contacts/{id}/plusAppend`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_plus_append(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsPlusAppendResponse`
- **Returns (raw)**: `ApiResult[ContactsPlusAppendResponse, RetrieveContactPlusAppendErrorBody]`
- **Error**: `RetrieveContactPlusAppendErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsPlusAppend404ErrorRetrieveContactPlusAppend` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsPlusAppendResponse` | `activecampaign/models/contacts_plus_append_response.py` |
| `RetrieveContactPlusAppendErrorBody` | `activecampaign/errors/retrieve_contact_plus_append_error.py` |
| `ContactsPlusAppend404ErrorRetrieveContactPlusAppend` | `activecampaign/models/contacts_plus_append404_error_retrieve_contact_plus_append.py` |

### client.contacts.retrieve_contact_tracking_logs

- **Route**: `GET /contacts/{id}/trackingLogs`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_contact_tracking_logs(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ContactsTrackingLogsResponse`
- **Returns (raw)**: `ApiResult[ContactsTrackingLogsResponse, RetrieveContactTrackingLogsErrorBody]`
- **Error**: `RetrieveContactTrackingLogsErrorBody` — **Case A (typed)**
- **Error arms**: `ContactsTrackingLogs404ErrorRetrieveContactTrackingLogs` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsTrackingLogsResponse` | `activecampaign/models/contacts_tracking_logs_response.py` |
| `RetrieveContactTrackingLogsErrorBody` | `activecampaign/errors/retrieve_contact_tracking_logs_error.py` |
| `ContactsTrackingLogs404ErrorRetrieveContactTrackingLogs` | `activecampaign/models/contacts_tracking_logs404_error_retrieve_contact_tracking_logs.py` |

### client.contacts.sync_a_contacts_data

- **Route**: `POST /contact/sync`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def sync_a_contacts_data(*, body: ContactSyncRequest | ContactSyncRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ContactSyncResponse`
- **Returns (raw)**: `ApiResult[ContactSyncResponse, SyncAContactsDataErrorBody]`
- **Error**: `SyncAContactsDataErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactSyncRequest` | `activecampaign/models/contact_sync_request.py` |
| `ContactSyncRequestDict` | `activecampaign/models/contact_sync_request.py` |
| `ContactSyncResponse` | `activecampaign/models/contact_sync_response.py` |
| `SyncAContactsDataErrorBody` | `activecampaign/errors/sync_a_contacts_data_error.py` |

### client.contacts.update_a_contact_new

- **Route**: `PUT /contacts/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_contact_new(id_: int, *, body: ContactsRequestUpdateAContactNew | ContactsRequestUpdateAContactNewDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ContactsResponseUpdateAContactNew`
- **Returns (raw)**: `ApiResult[ContactsResponseUpdateAContactNew, UpdateAContactNewErrorBody]`
- **Error**: `UpdateAContactNewErrorBody` — **Case A (typed)**
- **Error arms**: `Contacts404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsRequestUpdateAContactNew` | `activecampaign/models/contacts_request_update_a_contact_new.py` |
| `ContactsRequestUpdateAContactNewDict` | `activecampaign/models/contacts_request_update_a_contact_new.py` |
| `ContactsResponseUpdateAContactNew` | `activecampaign/models/contacts_response_update_a_contact_new.py` |
| `UpdateAContactNewErrorBody` | `activecampaign/errors/update_a_contact_new_error.py` |
| `Contacts404ErrorModel` | `activecampaign/models/contacts404_error_model.py` |

### client.contacts.update_a_secondary_contact

- **Route**: `PUT /contactDeals/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_secondary_contact(id_: int, *, body: ContactDealsRequestUpdateASecondaryContact | ContactDealsRequestUpdateASecondaryContactDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ContactDealsResponseUpdateASecondaryContactWithDeals`
- **Returns (raw)**: `ApiResult[ContactDealsResponseUpdateASecondaryContactWithDeals, UpdateASecondaryContactErrorBody]`
- **Error**: `UpdateASecondaryContactErrorBody` — **Case A (typed)**
- **Error arms**: `ContactDeals404ErrorModel` [404] · `ContactDeals422ErrorModel` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactDealsRequestUpdateASecondaryContact` | `activecampaign/models/contact_deals_request_update_a_secondary_contact.py` |
| `ContactDealsRequestUpdateASecondaryContactDict` | `activecampaign/models/contact_deals_request_update_a_secondary_contact.py` |
| `ContactDealsResponseUpdateASecondaryContactWithDeals` | `activecampaign/models/contact_deals_response_update_a_secondary_contact_with_deals.py` |
| `UpdateASecondaryContactErrorBody` | `activecampaign/errors/update_a_secondary_contact_error.py` |
| `ContactDeals404ErrorModel` | `activecampaign/models/contact_deals404_error_model.py` |
| `ContactDeals422ErrorModel` | `activecampaign/models/contact_deals422_error_model.py` |

### client.contacts.update_list_status_for_contact

- **Route**: `POST /contactLists`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_list_status_for_contact(*, body: ContactListsRequest | ContactListsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ContactListsResponse`
- **Returns (raw)**: `ApiResult[ContactListsResponse, UpdateListStatusForContactErrorBody]`
- **Error**: `UpdateListStatusForContactErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactListsRequest` | `activecampaign/models/contact_lists_request.py` |
| `ContactListsRequestDict` | `activecampaign/models/contact_lists_request.py` |
| `ContactListsResponse` | `activecampaign/models/contact_lists_response.py` |
| `UpdateListStatusForContactErrorBody` | `activecampaign/errors/update_list_status_for_contact_error.py` |


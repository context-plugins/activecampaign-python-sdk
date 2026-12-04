<!-- Generated file — do not edit; regenerated with the SDK. -->

# Accounts — operations

Accessor: `client.accounts` · Source: `activecampaign/apis/accounts.py` · 25 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.accounts.bulk_create_a_custom_account_field_value

- **Route**: `POST /accountCustomFieldData/bulkCreate`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def bulk_create_a_custom_account_field_value(*, body: AccountCustomFieldDataBulkCreateRequest | AccountCustomFieldDataBulkCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AccountCustomFieldDataBulkCreateResponse`
- **Returns (raw)**: `ApiResult[AccountCustomFieldDataBulkCreateResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AccountCustomFieldDataBulkCreateRequest` | `activecampaign/models/account_custom_field_data_bulk_create_request.py` |
| `AccountCustomFieldDataBulkCreateRequestDict` | `activecampaign/models/account_custom_field_data_bulk_create_request.py` |
| `AccountCustomFieldDataBulkCreateResponse` | `activecampaign/models/account_custom_field_data_bulk_create_response.py` |

### client.accounts.bulk_delete_accounts

- **Route**: `DELETE /accounts/bulk_delete`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def bulk_delete_accounts(*, ids: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `ids` — query `[]ids`
- **Returns (parsed)**: `AccountsBulkDeleteResponse`
- **Returns (raw)**: `ApiResult[AccountsBulkDeleteResponse, BulkDeleteAccountsErrorBody]`
- **Error**: `BulkDeleteAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountsBulkDeleteResponse` | `activecampaign/models/accounts_bulk_delete_response.py` |
| `BulkDeleteAccountsErrorBody` | `activecampaign/errors/bulk_delete_accounts_error.py` |

### client.accounts.bulk_update_a_custom_account_field_value

- **Route**: `PATCH /accountCustomFieldData/bulkUpdate`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def bulk_update_a_custom_account_field_value(*, body: AccountCustomFieldDataBulkUpdateRequest | AccountCustomFieldDataBulkUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AccountCustomFieldDataBulkUpdateResponse`
- **Returns (raw)**: `ApiResult[AccountCustomFieldDataBulkUpdateResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AccountCustomFieldDataBulkUpdateRequest` | `activecampaign/models/account_custom_field_data_bulk_update_request.py` |
| `AccountCustomFieldDataBulkUpdateRequestDict` | `activecampaign/models/account_custom_field_data_bulk_update_request.py` |
| `AccountCustomFieldDataBulkUpdateResponse` | `activecampaign/models/account_custom_field_data_bulk_update_response.py` |

### client.accounts.create_a_custom_field_value

- **Route**: `POST /accountCustomFieldData`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_custom_field_value(*, body: AccountCustomFieldDataRequest | AccountCustomFieldDataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AccountCustomFieldDataResponse`
- **Returns (raw)**: `ApiResult[AccountCustomFieldDataResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AccountCustomFieldDataRequest` | `activecampaign/models/account_custom_field_data_request.py` |
| `AccountCustomFieldDataRequestDict` | `activecampaign/models/account_custom_field_data_request.py` |
| `AccountCustomFieldDataResponse` | `activecampaign/models/account_custom_field_data_response.py` |

### client.accounts.create_a_customfieldmeta

- **Route**: `POST /accountCustomFieldMeta`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_customfieldmeta(*, body: AccountCustomFieldMetaRequest | AccountCustomFieldMetaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AccountCustomFieldMetaResponse`
- **Returns (raw)**: `ApiResult[AccountCustomFieldMetaResponse, CreateACustomfieldmetaErrorBody]`
- **Error**: `CreateACustomfieldmetaErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountCustomFieldMetaRequest` | `activecampaign/models/account_custom_field_meta_request.py` |
| `AccountCustomFieldMetaRequestDict` | `activecampaign/models/account_custom_field_meta_request.py` |
| `AccountCustomFieldMetaResponse` | `activecampaign/models/account_custom_field_meta_response.py` |
| `CreateACustomfieldmetaErrorBody` | `activecampaign/errors/create_a_customfieldmeta_error.py` |

### client.accounts.create_an_account_1

- **Route**: `POST /accountContacts`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_an_account_1(*, body: AccountContactsRequest | AccountContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AccountContactsResponse`
- **Returns (raw)**: `ApiResult[AccountContactsResponse, CreateAnAccount1ErrorBody]`
- **Error**: `CreateAnAccount1ErrorBody` — **Case A (typed)**
- **Error arms**: `AccountContacts422ErrorCreateAnAccount1` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountContactsRequest` | `activecampaign/models/account_contacts_request.py` |
| `AccountContactsRequestDict` | `activecampaign/models/account_contacts_request.py` |
| `AccountContactsResponse` | `activecampaign/models/account_contacts_response.py` |
| `CreateAnAccount1ErrorBody` | `activecampaign/errors/create_an_account1_error.py` |
| `AccountContacts422ErrorCreateAnAccount1` | `activecampaign/models/account_contacts422_error_create_an_account1.py` |

### client.accounts.create_an_account_new

- **Route**: `POST /accounts`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_an_account_new(*, body: AccountsRequest | AccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AccountsResponse`
- **Returns (raw)**: `ApiResult[AccountsResponse, CreateAnAccountNewErrorBody]`
- **Error**: `CreateAnAccountNewErrorBody` — **Case A (typed)**
- **Error arms**: `Accounts422ErrorCreateAnAccountNew` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountsRequest` | `activecampaign/models/accounts_request.py` |
| `AccountsRequestDict` | `activecampaign/models/accounts_request.py` |
| `AccountsResponse` | `activecampaign/models/accounts_response.py` |
| `CreateAnAccountNewErrorBody` | `activecampaign/errors/create_an_account_new_error.py` |
| `Accounts422ErrorCreateAnAccountNew` | `activecampaign/models/accounts422_error_create_an_account_new.py` |

### client.accounts.create_an_account_note

- **Route**: `POST /accounts/{id}/notes`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_an_account_note(id_: str, *, body: AccountsNotesRequest | AccountsNotesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AccountsNotesResponse`
- **Returns (raw)**: `ApiResult[AccountsNotesResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AccountsNotesRequest` | `activecampaign/models/accounts_notes_request.py` |
| `AccountsNotesRequestDict` | `activecampaign/models/accounts_notes_request.py` |
| `AccountsNotesResponse` | `activecampaign/models/accounts_notes_response.py` |

### client.accounts.delete_a_custom_field

- **Route**: `DELETE /accountCustomFieldMeta/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_custom_field(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AccountCustomFieldMetaResponseDeleteACustomField`
- **Returns (raw)**: `ApiResult[AccountCustomFieldMetaResponseDeleteACustomField, DeleteACustomFieldErrorBody]`
- **Error**: `DeleteACustomFieldErrorBody` — **Case A (typed)**
- **Error arms**: `AccountCustomFieldMeta404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountCustomFieldMetaResponseDeleteACustomField` | `activecampaign/models/account_custom_field_meta_response_delete_a_custom_field.py` |
| `DeleteACustomFieldErrorBody` | `activecampaign/errors/delete_a_custom_field_error.py` |
| `AccountCustomFieldMeta404ErrorModel` | `activecampaign/models/account_custom_field_meta404_error_model.py` |

### client.accounts.delete_a_custom_field_value

- **Route**: `DELETE /accountCustomFieldData/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_custom_field_value(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AccountCustomFieldDataResponseDeleteACustomFieldValue`
- **Returns (raw)**: `ApiResult[AccountCustomFieldDataResponseDeleteACustomFieldValue, DeleteACustomFieldValueErrorBody]`
- **Error**: `DeleteACustomFieldValueErrorBody` — **Case A (typed)**
- **Error arms**: `AccountCustomFieldData404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountCustomFieldDataResponseDeleteACustomFieldValue` | `activecampaign/models/account_custom_field_data_response_delete_a_custom_field_value.py` |
| `DeleteACustomFieldValueErrorBody` | `activecampaign/errors/delete_a_custom_field_value_error.py` |
| `AccountCustomFieldData404ErrorModel` | `activecampaign/models/account_custom_field_data404_error_model.py` |

### client.accounts.delete_an_account

- **Route**: `DELETE /accounts/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_an_account(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAnAccountErrorBody]`
- **Error**: `DeleteAnAccountErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAnAccountErrorBody` | `activecampaign/errors/delete_an_account_error.py` |

### client.accounts.delete_an_association_1

- **Route**: `DELETE /accountContacts/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_an_association_1(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAnAssociation1ErrorBody]`
- **Error**: `DeleteAnAssociation1ErrorBody` — **Case A (typed)**
- **Error arms**: `AccountContacts404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAnAssociation1ErrorBody` | `activecampaign/errors/delete_an_association1_error.py` |
| `AccountContacts404ErrorModel` | `activecampaign/models/account_contacts404_error_model.py` |

### client.accounts.list_all_accounts

- **Route**: `GET /accounts`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_accounts(*, search: str | None = None, count_deals: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `search` — query · `count_deals` — query
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, ListAllAccountsErrorBody]`
- **Error**: `ListAllAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAllAccountsErrorBody` | `activecampaign/errors/list_all_accounts_error.py` |

### client.accounts.list_all_associations_1

- **Route**: `GET /accountContacts`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_associations_1(*, filters_contact: int | None = None, filters_account: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_contact` — query `filters[contact]` · `filters_account` — query `filters[account]`
- **Returns (parsed)**: `AccountContactsResponseListAllAssociations1`
- **Returns (raw)**: `ApiResult[AccountContactsResponseListAllAssociations1, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AccountContactsResponseListAllAssociations1` | `activecampaign/models/account_contacts_response_list_all_associations1.py` |

### client.accounts.list_all_custom_field_values_2

- **Route**: `GET /accountCustomFieldData`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_custom_field_values_2(*, filters_customer_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_customer_account_id` — query `filters[customerAccountId]`
- **Returns (parsed)**: `AccountCustomFieldDataResponseListAllCustomFieldValues2`
- **Returns (raw)**: `ApiResult[AccountCustomFieldDataResponseListAllCustomFieldValues2, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AccountCustomFieldDataResponseListAllCustomFieldValues2` | `activecampaign/models/account_custom_field_data_response_list_all_custom_field_values2.py` |

### client.accounts.list_all_custom_fields_meta

- **Route**: `GET /accountCustomFieldMeta`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_custom_fields_meta(*, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query
- **Returns (parsed)**: `AccountCustomFieldMetaResponseListAllCustomFieldsMeta`
- **Returns (raw)**: `ApiResult[AccountCustomFieldMetaResponseListAllCustomFieldsMeta, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AccountCustomFieldMetaResponseListAllCustomFieldsMeta` | `activecampaign/models/account_custom_field_meta_response_list_all_custom_fields_meta.py` |

### client.accounts.retrieve_a_custom_field_meta

- **Route**: `GET /accountCustomFieldMeta/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_custom_field_meta(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AccountCustomFieldMetaResponse`
- **Returns (raw)**: `ApiResult[AccountCustomFieldMetaResponse, RetrieveACustomFieldMetaErrorBody]`
- **Error**: `RetrieveACustomFieldMetaErrorBody` — **Case A (typed)**
- **Error arms**: `AccountCustomFieldMeta404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountCustomFieldMetaResponse` | `activecampaign/models/account_custom_field_meta_response.py` |
| `RetrieveACustomFieldMetaErrorBody` | `activecampaign/errors/retrieve_a_custom_field_meta_error.py` |
| `AccountCustomFieldMeta404ErrorModel` | `activecampaign/models/account_custom_field_meta404_error_model.py` |

### client.accounts.retrieve_a_custom_field_value

- **Route**: `GET /accountCustomFieldData/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_custom_field_value(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AccountCustomFieldDataResponseRetrieveACustomFieldValue`
- **Returns (raw)**: `ApiResult[AccountCustomFieldDataResponseRetrieveACustomFieldValue, RetrieveACustomFieldValueErrorBody]`
- **Error**: `RetrieveACustomFieldValueErrorBody` — **Case A (typed)**
- **Error arms**: `AccountCustomFieldData404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountCustomFieldDataResponseRetrieveACustomFieldValue` | `activecampaign/models/account_custom_field_data_response_retrieve_a_custom_field_value.py` |
| `RetrieveACustomFieldValueErrorBody` | `activecampaign/errors/retrieve_a_custom_field_value_error.py` |
| `AccountCustomFieldData404ErrorModel` | `activecampaign/models/account_custom_field_data404_error_model.py` |

### client.accounts.retrieve_an_account

- **Route**: `GET /accounts/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_an_account(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AccountsResponseRetrieveAnAccount`
- **Returns (raw)**: `ApiResult[AccountsResponseRetrieveAnAccount, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AccountsResponseRetrieveAnAccount` | `activecampaign/models/accounts_response_retrieve_an_account.py` |

### client.accounts.retrieve_an_association

- **Route**: `GET /accountContacts/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_an_association(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AccountContactsResponseRetrieveAnAssociation`
- **Returns (raw)**: `ApiResult[AccountContactsResponseRetrieveAnAssociation, RetrieveAnAssociationErrorBody]`
- **Error**: `RetrieveAnAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `AccountContacts404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountContactsResponseRetrieveAnAssociation` | `activecampaign/models/account_contacts_response_retrieve_an_association.py` |
| `RetrieveAnAssociationErrorBody` | `activecampaign/errors/retrieve_an_association_error.py` |
| `AccountContacts404ErrorModel` | `activecampaign/models/account_contacts404_error_model.py` |

### client.accounts.update_a_account_note

- **Route**: `PUT /accounts/{id}/notes/{noteid}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_account_note(id_: str, noteid: str, *, body: AccountsNotesRequest | AccountsNotesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `noteid`
- **Params**: `id_` — path `id` · `noteid` — path · `body` — JSON body
- **Returns (parsed)**: `AccountsNotesResponseUpdateAAccountNote`
- **Returns (raw)**: `ApiResult[AccountsNotesResponseUpdateAAccountNote, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AccountsNotesRequest` | `activecampaign/models/accounts_notes_request.py` |
| `AccountsNotesRequestDict` | `activecampaign/models/accounts_notes_request.py` |
| `AccountsNotesResponseUpdateAAccountNote` | `activecampaign/models/accounts_notes_response_update_a_account_note.py` |

### client.accounts.update_a_custom_field

- **Route**: `PUT /accountCustomFieldMeta/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_custom_field(id_: int, *, body: AccountCustomFieldMetaRequestUpdateACustomField | AccountCustomFieldMetaRequestUpdateACustomFieldDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AccountCustomFieldMetaResponse`
- **Returns (raw)**: `ApiResult[AccountCustomFieldMetaResponse, UpdateACustomFieldErrorBody]`
- **Error**: `UpdateACustomFieldErrorBody` — **Case A (typed)**
- **Error arms**: `AccountCustomFieldMeta404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountCustomFieldMetaRequestUpdateACustomField` | `activecampaign/models/account_custom_field_meta_request_update_a_custom_field.py` |
| `AccountCustomFieldMetaRequestUpdateACustomFieldDict` | `activecampaign/models/account_custom_field_meta_request_update_a_custom_field.py` |
| `AccountCustomFieldMetaResponse` | `activecampaign/models/account_custom_field_meta_response.py` |
| `UpdateACustomFieldErrorBody` | `activecampaign/errors/update_a_custom_field_error.py` |
| `AccountCustomFieldMeta404ErrorModel` | `activecampaign/models/account_custom_field_meta404_error_model.py` |

### client.accounts.update_a_custom_field_value

- **Route**: `PUT /accountCustomFieldData/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_custom_field_value(id_: int, *, body: AccountCustomFieldDataRequestUpdateACustomFieldValue | AccountCustomFieldDataRequestUpdateACustomFieldValueDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AccountCustomFieldDataResponseUpdateACustomFieldValue`
- **Returns (raw)**: `ApiResult[AccountCustomFieldDataResponseUpdateACustomFieldValue, UpdateACustomFieldValueErrorBody]`
- **Error**: `UpdateACustomFieldValueErrorBody` — **Case A (typed)**
- **Error arms**: `AccountCustomFieldData404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountCustomFieldDataRequestUpdateACustomFieldValue` | `activecampaign/models/account_custom_field_data_request_update_a_custom_field_value.py` |
| `AccountCustomFieldDataRequestUpdateACustomFieldValueDict` | `activecampaign/models/account_custom_field_data_request_update_a_custom_field_value.py` |
| `AccountCustomFieldDataResponseUpdateACustomFieldValue` | `activecampaign/models/account_custom_field_data_response_update_a_custom_field_value.py` |
| `UpdateACustomFieldValueErrorBody` | `activecampaign/errors/update_a_custom_field_value_error.py` |
| `AccountCustomFieldData404ErrorModel` | `activecampaign/models/account_custom_field_data404_error_model.py` |

### client.accounts.update_an_account_new

- **Route**: `PUT /accounts/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_an_account_new(id_: int, *, body: AccountsRequestUpdateAnAccountNew | AccountsRequestUpdateAnAccountNewDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AccountsResponse`
- **Returns (raw)**: `ApiResult[AccountsResponse, UpdateAnAccountNewErrorBody]`
- **Error**: `UpdateAnAccountNewErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountsRequestUpdateAnAccountNew` | `activecampaign/models/accounts_request_update_an_account_new.py` |
| `AccountsRequestUpdateAnAccountNewDict` | `activecampaign/models/accounts_request_update_an_account_new.py` |
| `AccountsResponse` | `activecampaign/models/accounts_response.py` |
| `UpdateAnAccountNewErrorBody` | `activecampaign/errors/update_an_account_new_error.py` |

### client.accounts.update_an_association_1

- **Route**: `PUT /accountContacts/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_an_association_1(id_: int, *, body: AccountContactsRequest | AccountContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AccountContactsResponseUpdateAnAssociation1`
- **Returns (raw)**: `ApiResult[AccountContactsResponseUpdateAnAssociation1, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AccountContactsRequest` | `activecampaign/models/account_contacts_request.py` |
| `AccountContactsRequestDict` | `activecampaign/models/account_contacts_request.py` |
| `AccountContactsResponseUpdateAnAssociation1` | `activecampaign/models/account_contacts_response_update_an_association1.py` |


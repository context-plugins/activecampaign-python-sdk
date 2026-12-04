<!-- Generated file — do not edit; regenerated with the SDK. -->

# Fields — operations

Accessor: `client.fields` · Source: `activecampaign/apis/fields.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fields.create_a_contact_custom_field

- **Route**: `POST /fields`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_contact_custom_field(*, body: FieldsRequest | FieldsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FieldsResponse`
- **Returns (raw)**: `ApiResult[FieldsResponse, CreateAContactCustomFieldErrorBody]`
- **Error**: `CreateAContactCustomFieldErrorBody` — **Case A (typed)**
- **Error arms**: `Fields403ErrorModel` [403] · `FieldsResponseCreateAContactCustomFieldOneOf` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldsRequest` | `activecampaign/models/fields_request.py` |
| `FieldsRequestDict` | `activecampaign/models/fields_request.py` |
| `FieldsResponse` | `activecampaign/models/fields_response.py` |
| `CreateAContactCustomFieldErrorBody` | `activecampaign/errors/create_a_contact_custom_field_error.py` |
| `Fields403ErrorModel` | `activecampaign/models/fields403_error_model.py` |
| `FieldsResponseCreateAContactCustomFieldOneOf` | `activecampaign/models/unions/fields_response_create_a_contact_custom_field_one_of.py` |

### client.fields.create_a_custom_field_relationship_to_lists

- **Route**: `POST /fieldRels`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_custom_field_relationship_to_lists(*, body: FieldRelsRequest | FieldRelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FieldRelsResponse`
- **Returns (raw)**: `ApiResult[FieldRelsResponse, CreateACustomFieldRelationshipToListsErrorBody]`
- **Error**: `CreateACustomFieldRelationshipToListsErrorBody` — **Case A (typed)**
- **Error arms**: `FieldRels403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldRelsRequest` | `activecampaign/models/field_rels_request.py` |
| `FieldRelsRequestDict` | `activecampaign/models/field_rels_request.py` |
| `FieldRelsResponse` | `activecampaign/models/field_rels_response.py` |
| `CreateACustomFieldRelationshipToListsErrorBody` | `activecampaign/errors/create_a_custom_field_relationship_to_lists_error.py` |
| `FieldRels403ErrorModel` | `activecampaign/models/field_rels403_error_model.py` |

### client.fields.create_custom_field_options

- **Route**: `POST /fieldOption/bulk`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_custom_field_options(*, body: FieldOptionBulkRequest | FieldOptionBulkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FieldOptionBulkResponse`
- **Returns (raw)**: `ApiResult[FieldOptionBulkResponse, CreateCustomFieldOptionsErrorBody]`
- **Error**: `CreateCustomFieldOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `FieldOptionBulk422ErrorCreateCustomFieldOptions` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldOptionBulkRequest` | `activecampaign/models/field_option_bulk_request.py` |
| `FieldOptionBulkRequestDict` | `activecampaign/models/field_option_bulk_request.py` |
| `FieldOptionBulkResponse` | `activecampaign/models/field_option_bulk_response.py` |
| `CreateCustomFieldOptionsErrorBody` | `activecampaign/errors/create_custom_field_options_error.py` |
| `FieldOptionBulk422ErrorCreateCustomFieldOptions` | `activecampaign/models/field_option_bulk422_error_create_custom_field_options.py` |

### client.fields.create_fieldvalue

- **Route**: `POST /fieldValues`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_fieldvalue(*, body: FieldValuesRequest | FieldValuesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FieldValuesResponse`
- **Returns (raw)**: `ApiResult[FieldValuesResponse, CreateFieldvalueErrorBody]`
- **Error**: `CreateFieldvalueErrorBody` — **Case A (typed)**
- **Error arms**: `FieldValues403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldValuesRequest` | `activecampaign/models/field_values_request.py` |
| `FieldValuesRequestDict` | `activecampaign/models/field_values_request.py` |
| `FieldValuesResponse` | `activecampaign/models/field_values_response.py` |
| `CreateFieldvalueErrorBody` | `activecampaign/errors/create_fieldvalue_error.py` |
| `FieldValues403ErrorModel` | `activecampaign/models/field_values403_error_model.py` |

### client.fields.delete_a_custom_field_relationship_to_lists

- **Route**: `DELETE /fieldRels/{fieldRelId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_custom_field_relationship_to_lists(field_rel_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `field_rel_id`
- **Params**: `field_rel_id` — path `fieldRelId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteACustomFieldRelationshipToListsErrorBody]`
- **Error**: `DeleteACustomFieldRelationshipToListsErrorBody` — **Case A (typed)**
- **Error arms**: `FieldRels403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteACustomFieldRelationshipToListsErrorBody` | `activecampaign/errors/delete_a_custom_field_relationship_to_lists_error.py` |
| `FieldRels403ErrorModel` | `activecampaign/models/field_rels403_error_model.py` |

### client.fields.delete_a_field

- **Route**: `DELETE /fields/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_field(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAFieldErrorBody]`
- **Error**: `DeleteAFieldErrorBody` — **Case A (typed)**
- **Error arms**: `Fields404ErrorDeleteAField` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAFieldErrorBody` | `activecampaign/errors/delete_a_field_error.py` |
| `Fields404ErrorDeleteAField` | `activecampaign/models/fields404_error_delete_a_field.py` |

### client.fields.delete_a_fieldvalue_1

- **Route**: `DELETE /fieldValues/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_fieldvalue_1(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAFieldvalue1ErrorBody]`
- **Error**: `DeleteAFieldvalue1ErrorBody` — **Case A (typed)**
- **Error arms**: `FieldValues403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAFieldvalue1ErrorBody` | `activecampaign/errors/delete_a_fieldvalue1_error.py` |
| `FieldValues403ErrorModel` | `activecampaign/models/field_values403_error_model.py` |

### client.fields.list_all_custom_field_values

- **Route**: `GET /fieldValues`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_custom_field_values(*, filters_fieldid: str | None = None, filters_val: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_fieldid` — query `filters[fieldid]` · `filters_val` — query `filters[val]`
- **Returns (parsed)**: `FieldValuesResponseListAllCustomFieldValues`
- **Returns (raw)**: `ApiResult[FieldValuesResponseListAllCustomFieldValues, ListAllCustomFieldValuesErrorBody]`
- **Error**: `ListAllCustomFieldValuesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldValuesResponseListAllCustomFieldValues` | `activecampaign/models/field_values_response_list_all_custom_field_values.py` |
| `ListAllCustomFieldValuesErrorBody` | `activecampaign/errors/list_all_custom_field_values_error.py` |

### client.fields.retrieve_a_custom_field_contact

- **Route**: `GET /fields/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_custom_field_contact(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FieldsResponseRetrieveACustomFieldContact`
- **Returns (raw)**: `ApiResult[FieldsResponseRetrieveACustomFieldContact, RetrieveACustomFieldContactErrorBody]`
- **Error**: `RetrieveACustomFieldContactErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldsResponseRetrieveACustomFieldContact` | `activecampaign/models/fields_response_retrieve_a_custom_field_contact.py` |
| `RetrieveACustomFieldContactErrorBody` | `activecampaign/errors/retrieve_a_custom_field_contact_error.py` |

### client.fields.retrieve_a_fieldvalues

- **Route**: `GET /fieldValues/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_fieldvalues(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FieldValuesResponseRetrieveAFieldvalues`
- **Returns (raw)**: `ApiResult[FieldValuesResponseRetrieveAFieldvalues, RetrieveAFieldvaluesErrorBody]`
- **Error**: `RetrieveAFieldvaluesErrorBody` — **Case A (typed)**
- **Error arms**: `FieldValues403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldValuesResponseRetrieveAFieldvalues` | `activecampaign/models/field_values_response_retrieve_a_fieldvalues.py` |
| `RetrieveAFieldvaluesErrorBody` | `activecampaign/errors/retrieve_a_fieldvalues_error.py` |
| `FieldValues403ErrorModel` | `activecampaign/models/field_values403_error_model.py` |

### client.fields.retrieve_fields

- **Route**: `GET /fields`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_fields(*, limit: int | None = 100, filters_perstag: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `filters_perstag` — query `filters[perstag]`
- **Returns (parsed)**: `FieldsResponse`
- **Returns (raw)**: `ApiResult[FieldsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `FieldsResponse` | `activecampaign/models/fields_response.py` |

### client.fields.update_a_custom_field_value_for_contact

- **Route**: `PUT /fieldValues/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_custom_field_value_for_contact(id_: str, *, body: FieldValuesRequestUpdateACustomFieldValueForContact | FieldValuesRequestUpdateACustomFieldValueForContactDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `FieldValuesResponseUpdateACustomFieldValueForContact`
- **Returns (raw)**: `ApiResult[FieldValuesResponseUpdateACustomFieldValueForContact, UpdateACustomFieldValueForContactErrorBody]`
- **Error**: `UpdateACustomFieldValueForContactErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldValuesRequestUpdateACustomFieldValueForContact` | `activecampaign/models/field_values_request_update_a_custom_field_value_for_contact.py` |
| `FieldValuesRequestUpdateACustomFieldValueForContactDict` | `activecampaign/models/field_values_request_update_a_custom_field_value_for_contact.py` |
| `FieldValuesResponseUpdateACustomFieldValueForContact` | `activecampaign/models/field_values_response_update_a_custom_field_value_for_contact.py` |
| `UpdateACustomFieldValueForContactErrorBody` | `activecampaign/errors/update_a_custom_field_value_for_contact_error.py` |

### client.fields.update_a_field

- **Route**: `PUT /fields/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_field(id_: int, *, body: FieldsRequestUpdateAField | FieldsRequestUpdateAFieldDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `FieldsResponseUpdateAField`
- **Returns (raw)**: `ApiResult[FieldsResponseUpdateAField, UpdateAFieldErrorBody]`
- **Error**: `UpdateAFieldErrorBody` — **Case A (typed)**
- **Error arms**: `Fields403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldsRequestUpdateAField` | `activecampaign/models/fields_request_update_a_field.py` |
| `FieldsRequestUpdateAFieldDict` | `activecampaign/models/fields_request_update_a_field.py` |
| `FieldsResponseUpdateAField` | `activecampaign/models/fields_response_update_a_field.py` |
| `UpdateAFieldErrorBody` | `activecampaign/errors/update_a_field_error.py` |
| `Fields403ErrorModel` | `activecampaign/models/fields403_error_model.py` |


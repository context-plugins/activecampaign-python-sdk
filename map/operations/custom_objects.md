<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomObjects — operations

Accessor: `client.custom_objects` · Source: `activecampaign/apis/custom_objects.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_objects.create_a_child_schema

- **Route**: `POST /customObjects/schemas/{id}/child`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_child_schema(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `CustomObjectsSchemasChildResponse`
- **Returns (raw)**: `ApiResult[CustomObjectsSchemasChildResponse, CreateAChildSchemaErrorBody]`
- **Error**: `CreateAChildSchemaErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomObjectsSchemasChildResponse` | `activecampaign/models/custom_objects_schemas_child_response.py` |
| `CreateAChildSchemaErrorBody` | `activecampaign/errors/create_a_child_schema_error.py` |

### client.custom_objects.create_a_public_schema

- **Route**: `POST /customObjects/schemas/public`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_public_schema(*, body: CustomObjectsSchemasPublicRequest | CustomObjectsSchemasPublicRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CustomObjectsSchemasPublicResponse`
- **Returns (raw)**: `ApiResult[CustomObjectsSchemasPublicResponse, CreateAPublicSchemaErrorBody]`
- **Error**: `CreateAPublicSchemaErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomObjectsSchemasPublicRequest` | `activecampaign/models/custom_objects_schemas_public_request.py` |
| `CustomObjectsSchemasPublicRequestDict` | `activecampaign/models/custom_objects_schemas_public_request.py` |
| `CustomObjectsSchemasPublicResponse` | `activecampaign/models/custom_objects_schemas_public_response.py` |
| `CreateAPublicSchemaErrorBody` | `activecampaign/errors/create_a_public_schema_error.py` |

### client.custom_objects.create_a_schema

- **Route**: `POST /customObjects/schemas`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_schema(*, body: CustomObjectsSchemasRequest | CustomObjectsSchemasRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CustomObjectsSchemasResponseWithSchema`
- **Returns (raw)**: `ApiResult[CustomObjectsSchemasResponseWithSchema, CreateASchemaErrorBody]`
- **Error**: `CreateASchemaErrorBody` — **Case A (typed)**
- **Error arms**: `CustomObjectsSchemasResponseCreateASchema` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomObjectsSchemasRequest` | `activecampaign/models/custom_objects_schemas_request.py` |
| `CustomObjectsSchemasRequestDict` | `activecampaign/models/custom_objects_schemas_request.py` |
| `CustomObjectsSchemasResponseWithSchema` | `activecampaign/models/custom_objects_schemas_response_with_schema.py` |
| `CreateASchemaErrorBody` | `activecampaign/errors/create_a_schema_error.py` |
| `CustomObjectsSchemasResponseCreateASchema` | `activecampaign/models/unions/custom_objects_schemas_response_create_a_schema.py` |

### client.custom_objects.create_or_update_record

- **Route**: `POST /customObjects/records/{schemaId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_or_update_record(schema_id: str, *, body: CustomObjectsRecordsRequest | CustomObjectsRecordsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `schema_id`
- **Params**: `schema_id` — path `schemaId` · `body` — JSON body
- **Returns (parsed)**: `CustomObjectsRecordsResponseCreateOrUpdateRecord`
- **Returns (raw)**: `ApiResult[CustomObjectsRecordsResponseCreateOrUpdateRecord, CreateOrUpdateRecordErrorBody]`
- **Error**: `CreateOrUpdateRecordErrorBody` — **Case A (typed)**
- **Error arms**: `CustomObjectsRecords400ErrorModel` [400] · `CustomObjectsRecords422ErrorCreateOrUpdateRecord` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomObjectsRecordsRequest` | `activecampaign/models/custom_objects_records_request.py` |
| `CustomObjectsRecordsRequestDict` | `activecampaign/models/custom_objects_records_request.py` |
| `CustomObjectsRecordsResponseCreateOrUpdateRecord` | `activecampaign/models/custom_objects_records_response_create_or_update_record.py` |
| `CreateOrUpdateRecordErrorBody` | `activecampaign/errors/create_or_update_record_error.py` |
| `CustomObjectsRecords400ErrorModel` | `activecampaign/models/custom_objects_records400_error_model.py` |
| `CustomObjectsRecords422ErrorCreateOrUpdateRecord` | `activecampaign/models/custom_objects_records422_error_create_or_update_record.py` |

### client.custom_objects.delete_a_field_1

- **Route**: `DELETE /customObjects/schemas/{schemaId}/fields/{fieldId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_field_1(schema_id: str, field_id: str, *, show_fields: str | None = "all", request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `schema_id`, `field_id`
- **Params**: `schema_id` — path `schemaId` · `field_id` — path `fieldId` · `show_fields` — query `showFields`
- **Returns (parsed)**: `CustomObjectsSchemasFieldsResponseDeleteAField1`
- **Returns (raw)**: `ApiResult[CustomObjectsSchemasFieldsResponseDeleteAField1, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CustomObjectsSchemasFieldsResponseDeleteAField1` | `activecampaign/models/unions/custom_objects_schemas_fields_response_delete_a_field1.py` |

### client.custom_objects.delete_a_record

- **Route**: `DELETE /customObjects/records/{schemaId}/{recordId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_record(schema_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `schema_id`, `record_id`
- **Params**: `schema_id` — path `schemaId` · `record_id` — path `recordId`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, DeleteARecordErrorBody]`
- **Error**: `DeleteARecordErrorBody` — **Case A (typed)**
- **Error arms**: `CustomObjectsRecords400ErrorModel` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteARecordErrorBody` | `activecampaign/errors/delete_a_record_error.py` |
| `CustomObjectsRecords400ErrorModel` | `activecampaign/models/custom_objects_records400_error_model.py` |

### client.custom_objects.delete_a_record_by_external_id

- **Route**: `DELETE /customObjects/records/{schemaId}/external/{externalId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_record_by_external_id(schema_id: str, external_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `schema_id`, `external_id`
- **Params**: `schema_id` — path `schemaId` · `external_id` — path `externalId`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, DeleteARecordByExternalIdErrorBody]`
- **Error**: `DeleteARecordByExternalIdErrorBody` — **Case A (typed)**
- **Error arms**: `CustomObjectsRecordsExternal400ErrorDeleteARecordByExternalId` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteARecordByExternalIdErrorBody` | `activecampaign/errors/delete_a_record_by_external_id_error.py` |
| `CustomObjectsRecordsExternal400ErrorDeleteARecordByExternalId` | `activecampaign/models/custom_objects_records_external400_error_delete_a_record_by_external_id.py` |

### client.custom_objects.delete_a_schema

- **Route**: `DELETE /customObjects/schemas/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_schema(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, DeleteASchemaErrorBody]`
- **Error**: `DeleteASchemaErrorBody` — **Case A (typed)**
- **Error arms**: `CustomObjectsSchemas404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteASchemaErrorBody` | `activecampaign/errors/delete_a_schema_error.py` |
| `CustomObjectsSchemas404ErrorModel` | `activecampaign/models/custom_objects_schemas404_error_model.py` |

### client.custom_objects.get_a_single_record

- **Route**: `GET /customObjects/records/{schemaId}/{recordId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_a_single_record(schema_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `schema_id`, `record_id`
- **Params**: `schema_id` — path `schemaId` · `record_id` — path `recordId`
- **Returns (parsed)**: `CustomObjectsRecordsResponseGetASingleRecord`
- **Returns (raw)**: `ApiResult[CustomObjectsRecordsResponseGetASingleRecord, GetASingleRecordErrorBody]`
- **Error**: `GetASingleRecordErrorBody` — **Case A (typed)**
- **Error arms**: `CustomObjectsRecords400ErrorModel` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomObjectsRecordsResponseGetASingleRecord` | `activecampaign/models/custom_objects_records_response_get_a_single_record.py` |
| `GetASingleRecordErrorBody` | `activecampaign/errors/get_a_single_record_error.py` |
| `CustomObjectsRecords400ErrorModel` | `activecampaign/models/custom_objects_records400_error_model.py` |

### client.custom_objects.list_all_schemas

- **Route**: `GET /customObjects/schemas`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_schemas(*, limit: int | None = 20, offset: int | None = 0, orders: list[str] | None = None, filters: str | None = None, show_fields: str | None = "all", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `offset` — query · `orders` — query · `filters` — query · `show_fields` — query `showFields`
- **Returns (parsed)**: `CustomObjectsSchemasResponse`
- **Returns (raw)**: `ApiResult[CustomObjectsSchemasResponse, ListAllSchemasErrorBody]`
- **Error**: `ListAllSchemasErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomObjectsSchemasResponse` | `activecampaign/models/custom_objects_schemas_response.py` |
| `ListAllSchemasErrorBody` | `activecampaign/errors/list_all_schemas_error.py` |

### client.custom_objects.list_records_created_from_a_schema

- **Route**: `GET /customObjects/records/{schemaId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_records_created_from_a_schema(schema_id: str, *, limit: int | None = 20, offset: int | None = 0, filters: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `schema_id`
- **Params**: `schema_id` — path `schemaId` · `limit` — query · `offset` — query · `filters` — query
- **Returns (parsed)**: `CustomObjectsRecordsResponse`
- **Returns (raw)**: `ApiResult[CustomObjectsRecordsResponse, ListRecordsCreatedFromASchemaErrorBody]`
- **Error**: `ListRecordsCreatedFromASchemaErrorBody` — **Case A (typed)**
- **Error arms**: `CustomObjectsRecords400ErrorModel` [400] · `CustomObjectsRecords404ErrorListRecordsCreatedFromASchema` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomObjectsRecordsResponse` | `activecampaign/models/custom_objects_records_response.py` |
| `ListRecordsCreatedFromASchemaErrorBody` | `activecampaign/errors/list_records_created_from_a_schema_error.py` |
| `CustomObjectsRecords400ErrorModel` | `activecampaign/models/custom_objects_records400_error_model.py` |
| `CustomObjectsRecords404ErrorListRecordsCreatedFromASchema` | `activecampaign/models/custom_objects_records404_error_list_records_created_from_a_schema.py` |

### client.custom_objects.retrieve_a_schema

- **Route**: `GET /customObjects/schemas/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_schema(id_: str, *, show_fields: str | None = "all", request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `show_fields` — query `showFields`
- **Returns (parsed)**: `CustomObjectsSchemasResponseWithSchema`
- **Returns (raw)**: `ApiResult[CustomObjectsSchemasResponseWithSchema, RetrieveASchemaErrorBody]`
- **Error**: `RetrieveASchemaErrorBody` — **Case A (typed)**
- **Error arms**: `CustomObjectsSchemas404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomObjectsSchemasResponseWithSchema` | `activecampaign/models/custom_objects_schemas_response_with_schema.py` |
| `RetrieveASchemaErrorBody` | `activecampaign/errors/retrieve_a_schema_error.py` |
| `CustomObjectsSchemas404ErrorModel` | `activecampaign/models/custom_objects_schemas404_error_model.py` |

### client.custom_objects.update_a_schema

- **Route**: `PUT /customObjects/schemas/{schemaId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_schema(schema_id: str, *, show_fields: str | None = "all", validate_only: bool | None = False, body: CustomObjectsSchemasRequestUpdateASchema | CustomObjectsSchemasRequestUpdateASchemaDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `schema_id`
- **Params**: `schema_id` — path `schemaId` · `show_fields` — query `showFields` · `validate_only` — header `validateOnly` · `body` — JSON body
- **Returns (parsed)**: `CustomObjectsSchemasResponseUpdateASchema`
- **Returns (raw)**: `ApiResult[CustomObjectsSchemasResponseUpdateASchema, UpdateASchemaErrorBody]`
- **Error**: `UpdateASchemaErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [404] · `CustomObjectsSchemas422ErrorUpdateASchema` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomObjectsSchemasRequestUpdateASchema` | `activecampaign/models/custom_objects_schemas_request_update_a_schema.py` |
| `CustomObjectsSchemasRequestUpdateASchemaDict` | `activecampaign/models/custom_objects_schemas_request_update_a_schema.py` |
| `CustomObjectsSchemasResponseUpdateASchema` | `activecampaign/models/custom_objects_schemas_response_update_a_schema.py` |
| `UpdateASchemaErrorBody` | `activecampaign/errors/update_a_schema_error.py` |
| `CustomObjectsSchemas422ErrorUpdateASchema` | `activecampaign/models/custom_objects_schemas422_error_update_a_schema.py` |


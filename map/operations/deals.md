<!-- Generated file — do not edit; regenerated with the SDK. -->

# Deals — operations

Accessor: `client.deals` · Source: `activecampaign/apis/deals.py` · 47 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.deals.bulk_create_a_custom_deal_field_value

- **Route**: `POST /dealCustomFieldData/bulkCreate`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def bulk_create_a_custom_deal_field_value(*, body: DealCustomFieldDataBulkCreateRequest | DealCustomFieldDataBulkCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DealCustomFieldDataBulkCreateResponse`
- **Returns (raw)**: `ApiResult[DealCustomFieldDataBulkCreateResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DealCustomFieldDataBulkCreateRequest` | `activecampaign/models/deal_custom_field_data_bulk_create_request.py` |
| `DealCustomFieldDataBulkCreateRequestDict` | `activecampaign/models/deal_custom_field_data_bulk_create_request.py` |
| `DealCustomFieldDataBulkCreateResponse` | `activecampaign/models/deal_custom_field_data_bulk_create_response.py` |

### client.deals.bulk_update_a_custom_field_value

- **Route**: `PATCH /dealCustomFieldData/bulkUpdate`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def bulk_update_a_custom_field_value(*, body: DealCustomFieldDataBulkUpdateRequest | DealCustomFieldDataBulkUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DealCustomFieldDataBulkUpdateResponse`
- **Returns (raw)**: `ApiResult[DealCustomFieldDataBulkUpdateResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DealCustomFieldDataBulkUpdateRequest` | `activecampaign/models/deal_custom_field_data_bulk_update_request.py` |
| `DealCustomFieldDataBulkUpdateRequestDict` | `activecampaign/models/deal_custom_field_data_bulk_update_request.py` |
| `DealCustomFieldDataBulkUpdateResponse` | `activecampaign/models/deal_custom_field_data_bulk_update_response.py` |

### client.deals.bulk_update_deal_owners

- **Route**: `PATCH /deals/bulkUpdate`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def bulk_update_deal_owners(*, body: DealsBulkUpdateRequest | DealsBulkUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DealsBulkUpdateResponse`
- **Returns (raw)**: `ApiResult[DealsBulkUpdateResponse, BulkUpdateDealOwnersErrorBody]`
- **Error**: `BulkUpdateDealOwnersErrorBody` — **Case A (typed)**
- **Error arms**: `DealsBulkUpdate422ErrorBulkUpdateDealOwners` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealsBulkUpdateRequest` | `activecampaign/models/deals_bulk_update_request.py` |
| `DealsBulkUpdateRequestDict` | `activecampaign/models/deals_bulk_update_request.py` |
| `DealsBulkUpdateResponse` | `activecampaign/models/deals_bulk_update_response.py` |
| `BulkUpdateDealOwnersErrorBody` | `activecampaign/errors/bulk_update_deal_owners_error.py` |
| `DealsBulkUpdate422ErrorBulkUpdateDealOwners` | `activecampaign/models/deals_bulk_update422_error_bulk_update_deal_owners.py` |

### client.deals.create_a_deal_new

- **Route**: `POST /deals`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_deal_new(*, body: DealsRequest | DealsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, CreateADealNewErrorBody]`
- **Error**: `CreateADealNewErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealsRequest` | `activecampaign/models/deals_request.py` |
| `DealsRequestDict` | `activecampaign/models/deals_request.py` |
| `CreateADealNewErrorBody` | `activecampaign/errors/create_a_deal_new_error.py` |

### client.deals.create_a_deal_note

- **Route**: `POST /deals/{id}/notes`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_deal_note(id_: str, *, body: DealsNotesRequest | DealsNotesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DealsNotesResponse`
- **Returns (raw)**: `ApiResult[DealsNotesResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DealsNotesRequest` | `activecampaign/models/deals_notes_request.py` |
| `DealsNotesRequestDict` | `activecampaign/models/deals_notes_request.py` |
| `DealsNotesResponse` | `activecampaign/models/deals_notes_response.py` |

### client.deals.create_a_deal_role

- **Route**: `POST /dealRoles`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_deal_role(*, body: DealRolesRequest | DealRolesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DealRolesResponseCreateADealRole`
- **Returns (raw)**: `ApiResult[DealRolesResponseCreateADealRole, CreateADealRoleErrorBody]`
- **Error**: `CreateADealRoleErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealRolesRequest` | `activecampaign/models/deal_roles_request.py` |
| `DealRolesRequestDict` | `activecampaign/models/deal_roles_request.py` |
| `DealRolesResponseCreateADealRole` | `activecampaign/models/deal_roles_response_create_a_deal_role.py` |
| `CreateADealRoleErrorBody` | `activecampaign/errors/create_a_deal_role_error.py` |

### client.deals.create_a_deal_stage

- **Route**: `POST /dealStages`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_deal_stage(*, reorder: int | None = None, body: DealStagesRequest | DealStagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `reorder` — query · `body` — JSON body
- **Returns (parsed)**: `DealStagesResponse`
- **Returns (raw)**: `ApiResult[DealStagesResponse, CreateADealStageErrorBody]`
- **Error**: `CreateADealStageErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealStagesRequest` | `activecampaign/models/deal_stages_request.py` |
| `DealStagesRequestDict` | `activecampaign/models/deal_stages_request.py` |
| `DealStagesResponse` | `activecampaign/models/deal_stages_response.py` |
| `CreateADealStageErrorBody` | `activecampaign/errors/create_a_deal_stage_error.py` |

### client.deals.create_a_deal_task_type

- **Route**: `POST /dealTasktypes`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_deal_task_type(*, body: DealTasktypesRequest | DealTasktypesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DealTasktypesResponse`
- **Returns (raw)**: `ApiResult[DealTasktypesResponse, CreateADealTaskTypeErrorBody]`
- **Error**: `CreateADealTaskTypeErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealTasktypesRequest` | `activecampaign/models/deal_tasktypes_request.py` |
| `DealTasktypesRequestDict` | `activecampaign/models/deal_tasktypes_request.py` |
| `DealTasktypesResponse` | `activecampaign/models/deal_tasktypes_response.py` |
| `CreateADealTaskTypeErrorBody` | `activecampaign/errors/create_a_deal_task_type_error.py` |

### client.deals.create_a_pipeline

- **Route**: `POST /dealGroups`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_pipeline(*, body: DealGroupsRequest | DealGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DealGroupsResponse`
- **Returns (raw)**: `ApiResult[DealGroupsResponse, CreateAPipelineErrorBody]`
- **Error**: `CreateAPipelineErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealGroupsRequest` | `activecampaign/models/deal_groups_request.py` |
| `DealGroupsRequestDict` | `activecampaign/models/deal_groups_request.py` |
| `DealGroupsResponse` | `activecampaign/models/deal_groups_response.py` |
| `CreateAPipelineErrorBody` | `activecampaign/errors/create_a_pipeline_error.py` |

### client.deals.create_custom_deal_field_meta

- **Route**: `POST /dealCustomFieldMeta`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_custom_deal_field_meta(*, body: DealCustomFieldMetaRequest | DealCustomFieldMetaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DealCustomFieldMetaResponse`
- **Returns (raw)**: `ApiResult[DealCustomFieldMetaResponse, CreateCustomDealFieldMetaErrorBody]`
- **Error**: `CreateCustomDealFieldMetaErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealCustomFieldMetaRequest` | `activecampaign/models/deal_custom_field_meta_request.py` |
| `DealCustomFieldMetaRequestDict` | `activecampaign/models/deal_custom_field_meta_request.py` |
| `DealCustomFieldMetaResponse` | `activecampaign/models/deal_custom_field_meta_response.py` |
| `CreateCustomDealFieldMetaErrorBody` | `activecampaign/errors/create_custom_deal_field_meta_error.py` |

### client.deals.create_custom_deal_field_value

- **Route**: `POST /dealCustomFieldData`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_custom_deal_field_value(*, body: DealCustomFieldDataRequest | DealCustomFieldDataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DealCustomFieldDataResponse`
- **Returns (raw)**: `ApiResult[DealCustomFieldDataResponse, CreateCustomDealFieldValueErrorBody]`
- **Error**: `CreateCustomDealFieldValueErrorBody` — **Case A (typed)**
- **Error arms**: `DealCustomFieldDataResponseCreateCustomDealFieldValueOneOf` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealCustomFieldDataRequest` | `activecampaign/models/deal_custom_field_data_request.py` |
| `DealCustomFieldDataRequestDict` | `activecampaign/models/deal_custom_field_data_request.py` |
| `DealCustomFieldDataResponse` | `activecampaign/models/deal_custom_field_data_response.py` |
| `CreateCustomDealFieldValueErrorBody` | `activecampaign/errors/create_custom_deal_field_value_error.py` |
| `DealCustomFieldDataResponseCreateCustomDealFieldValueOneOf` | `activecampaign/models/unions/deal_custom_field_data_response_create_custom_deal_field_value_one_of.py` |

### client.deals.create_task

- **Route**: `POST /dealTasks`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_task(*, body: DealTasksRequest | DealTasksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, CreateTaskErrorBody]`
- **Error**: `CreateTaskErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealTasksRequest` | `activecampaign/models/deal_tasks_request.py` |
| `DealTasksRequestDict` | `activecampaign/models/deal_tasks_request.py` |
| `CreateTaskErrorBody` | `activecampaign/errors/create_task_error.py` |

### client.deals.delete_a_custom_deal_field_data

- **Route**: `DELETE /dealCustomFieldData/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_custom_deal_field_data(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DealCustomFieldDataResponseDeleteACustomDealFieldData`
- **Returns (raw)**: `ApiResult[DealCustomFieldDataResponseDeleteACustomDealFieldData, DeleteACustomDealFieldDataErrorBody]`
- **Error**: `DeleteACustomDealFieldDataErrorBody` — **Case A (typed)**
- **Error arms**: `DealCustomFieldData404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealCustomFieldDataResponseDeleteACustomDealFieldData` | `activecampaign/models/deal_custom_field_data_response_delete_a_custom_deal_field_data.py` |
| `DeleteACustomDealFieldDataErrorBody` | `activecampaign/errors/delete_a_custom_deal_field_data_error.py` |
| `DealCustomFieldData404ErrorModel` | `activecampaign/models/deal_custom_field_data404_error_model.py` |

### client.deals.delete_a_custom_deal_field_meta

- **Route**: `DELETE /dealCustomFieldMeta/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_custom_deal_field_meta(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DealCustomFieldMetaResponseDeleteACustomDealFieldMeta`
- **Returns (raw)**: `ApiResult[DealCustomFieldMetaResponseDeleteACustomDealFieldMeta, DeleteACustomDealFieldMetaErrorBody]`
- **Error**: `DeleteACustomDealFieldMetaErrorBody` — **Case A (typed)**
- **Error arms**: `DealCustomFieldMeta404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealCustomFieldMetaResponseDeleteACustomDealFieldMeta` | `activecampaign/models/deal_custom_field_meta_response_delete_a_custom_deal_field_meta.py` |
| `DeleteACustomDealFieldMetaErrorBody` | `activecampaign/errors/delete_a_custom_deal_field_meta_error.py` |
| `DealCustomFieldMeta404ErrorModel` | `activecampaign/models/deal_custom_field_meta404_error_model.py` |

### client.deals.delete_a_deal

- **Route**: `DELETE /deals/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_deal(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, DeleteADealErrorBody]`
- **Error**: `DeleteADealErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteADealErrorBody` | `activecampaign/errors/delete_a_deal_error.py` |

### client.deals.delete_a_deal_role

- **Route**: `DELETE /dealRoles/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_deal_role(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteADealRoleErrorBody]`
- **Error**: `DeleteADealRoleErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteADealRoleErrorBody` | `activecampaign/errors/delete_a_deal_role_error.py` |

### client.deals.delete_a_deal_stage

- **Route**: `DELETE /dealStages/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_deal_stage(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.deals.delete_a_deal_task_type

- **Route**: `DELETE /dealTasktypes/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_deal_task_type(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteADealTaskTypeErrorBody]`
- **Error**: `DeleteADealTaskTypeErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteADealTaskTypeErrorBody` | `activecampaign/errors/delete_a_deal_task_type_error.py` |

### client.deals.delete_a_pipeline

- **Route**: `DELETE /dealGroups/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_pipeline(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.deals.delete_task

- **Route**: `DELETE /dealTasks/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_task(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteTaskErrorBody]`
- **Error**: `DeleteTaskErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTaskErrorBody` | `activecampaign/errors/delete_task_error.py` |

### client.deals.get_task

- **Route**: `GET /dealTasks/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_task(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DealTasksResponseGetTask`
- **Returns (raw)**: `ApiResult[DealTasksResponseGetTask, GetTaskErrorBody]`
- **Error**: `GetTaskErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealTasksResponseGetTask` | `activecampaign/models/deal_tasks_response_get_task.py` |
| `GetTaskErrorBody` | `activecampaign/errors/get_task_error.py` |

### client.deals.list_all_custom_fielddata_field_values

- **Route**: `GET /dealCustomFieldData`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_custom_fielddata_field_values(*, filters_deal_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_deal_id` — query `filters[dealId]`
- **Returns (parsed)**: `DealCustomFieldDataResponseListAllCustomFielddataFieldValues`
- **Returns (raw)**: `ApiResult[DealCustomFieldDataResponseListAllCustomFielddataFieldValues, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DealCustomFieldDataResponseListAllCustomFielddataFieldValues` | `activecampaign/models/deal_custom_field_data_response_list_all_custom_fielddata_field_values.py` |

### client.deals.list_all_deal_activities

- **Route**: `GET /dealActivities`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_deal_activities(*, exclude: str | None = None, deal: str | None = None, filters_data_type: str | None = None, filters_data_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `exclude` — query · `deal` — query · `filters_data_type` — query `filters[data_type]` · `filters_data_id` — query `filters[data_id]`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, ListAllDealActivitiesErrorBody]`
- **Error**: `ListAllDealActivitiesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAllDealActivitiesErrorBody` | `activecampaign/errors/list_all_deal_activities_error.py` |

### client.deals.list_all_deal_roles

- **Route**: `GET /dealRoles`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_deal_roles(*, search: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `search` — query
- **Returns (parsed)**: `DealRolesResponse`
- **Returns (raw)**: `ApiResult[DealRolesResponse, ListAllDealRolesErrorBody]`
- **Error**: `ListAllDealRolesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealRolesResponse` | `activecampaign/models/deal_roles_response.py` |
| `ListAllDealRolesErrorBody` | `activecampaign/errors/list_all_deal_roles_error.py` |

### client.deals.list_all_deal_stages

- **Route**: `GET /dealStages`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_deal_stages(*, filters_title: str | None = None, filters_d_groupid: str | None = None, orders_title: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_title` — query `filters[title]` · `filters_d_groupid` — query `filters[d_groupid]` · `orders_title` — query `orders[title]`
- **Returns (parsed)**: `DealStagesResponseListAllDealStages`
- **Returns (raw)**: `ApiResult[DealStagesResponseListAllDealStages, ListAllDealStagesErrorBody]`
- **Error**: `ListAllDealStagesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealStagesResponseListAllDealStages` | `activecampaign/models/deal_stages_response_list_all_deal_stages.py` |
| `ListAllDealStagesErrorBody` | `activecampaign/errors/list_all_deal_stages_error.py` |

### client.deals.list_all_deal_task_types

- **Route**: `GET /dealTasktypes`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_deal_task_types(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `DealTasktypesResponseListAllDealTaskTypes`
- **Returns (raw)**: `ApiResult[DealTasktypesResponseListAllDealTaskTypes, ListAllDealTaskTypesErrorBody]`
- **Error**: `ListAllDealTaskTypesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealTasktypesResponseListAllDealTaskTypes` | `activecampaign/models/deal_tasktypes_response_list_all_deal_task_types.py` |
| `ListAllDealTaskTypesErrorBody` | `activecampaign/errors/list_all_deal_task_types_error.py` |

### client.deals.list_all_deals

- **Route**: `GET /deals`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_deals(*, filters_search: str | None = None, filters_search_field: str | None = None, filters_title: str | None = None, filters_stage: int | None = None, filters_group: int | None = None, filters_status: int | None = None, filters_owner: int | None = None, filters_nextdate_range: str | None = None, filters_tag: str | None = None, filters_tasktype: str | None = None, filters_created_before: Date | None = None, filters_created_after: Date | None = None, filters_updated_before: Date | None = None, filters_updated_after: Date | None = None, filters_organization: int | None = None, filters_minimum_value: int | None = None, filters_maximum_value: int | None = None, filters_score_greater_than: str | None = None, filters_score_less_than: str | None = None, filters_score: str | None = None, orders_title: str | None = "ASC", orders_value: str | None = "ASC", orders_cdate: str | None = "ASC", orders_contact_name: str | None = "ASC", orders_contact_orgname: str | None = "ASC", orders_next_action: str | None = "ASC", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_search` — query `filters[search]` · `filters_search_field` — query `filters[search_field]` · `filters_title` — query `filters[title]` · `filters_stage` — query `filters[stage]` · `filters_group` — query `filters[group]` · `filters_status` — query `filters[status]` · `filters_owner` — query `filters[owner]` · `filters_nextdate_range` — query `filters[nextdate_range]` · `filters_tag` — query `filters[tag]` · `filters_tasktype` — query `filters[tasktype]` · `filters_created_before` — query `filters[created_before]` · `filters_created_after` — query `filters[created_after]` · `filters_updated_before` — query `filters[updated_before]` · `filters_updated_after` — query `filters[updated_after]` · `filters_organization` — query `filters[organization]` · `filters_minimum_value` — query `filters[minimum_value]` · `filters_maximum_value` — query `filters[maximum_value]` · `filters_score_greater_than` — query `filters[score_greater_than]` · `filters_score_less_than` — query `filters[score_less_than]` · `filters_score` — query `filters[score]` · `orders_title` — query `orders[title]` · `orders_value` — query `orders[value]` · `orders_cdate` — query `orders[cdate]` · `orders_contact_name` — query `orders[contact_name]` · `orders_contact_orgname` — query `orders[contact_orgname]` · `orders_next_action` — query `orders[next-action]`
- **Returns (parsed)**: `DealsResponse`
- **Returns (raw)**: `ApiResult[DealsResponse, ListAllDealsErrorBody]`
- **Error**: `ListAllDealsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealsResponse` | `activecampaign/models/deals_response.py` |
| `ListAllDealsErrorBody` | `activecampaign/errors/list_all_deals_error.py` |

### client.deals.list_all_pipelines

- **Route**: `GET /dealGroups`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_pipelines(*, filters_title: str | None = None, filters_have_stages: int | None = None, orders_title: str | None = "ASC", orders_popular: str | None = "ASC", request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_title` — query `filters[title]` · `filters_have_stages` — query `filters[have_stages]` · `orders_title` — query `orders[title]` · `orders_popular` — query `orders[popular]`
- **Returns (parsed)**: `DealGroupsResponseListAllPipelines`
- **Returns (raw)**: `ApiResult[DealGroupsResponseListAllPipelines, ListAllPipelinesErrorBody]`
- **Error**: `ListAllPipelinesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealGroupsResponseListAllPipelines` | `activecampaign/models/deal_groups_response_list_all_pipelines.py` |
| `ListAllPipelinesErrorBody` | `activecampaign/errors/list_all_pipelines_error.py` |

### client.deals.list_all_tasks

- **Route**: `GET /dealTasks`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_tasks(*, filters_title: str | None = None, filters_reltype: str | None = None, filters_relid: int | None = None, filters_status: int | None = None, filters_note: str | None = None, filters_duedate: Date | None = None, filters_d_tasktypeid: int | None = None, filters_userid: int | None = None, filters_due_after: str | None = None, fitlers_due_before: str | None = None, filters_duedate_range: str | None = None, filters_assignee_userid: int | None = None, filters_outcome_id: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_title` — query `filters[title]` · `filters_reltype` — query `filters[reltype]` · `filters_relid` — query `filters[relid]` · `filters_status` — query `filters[status]` · `filters_note` — query `filters[note]` · `filters_duedate` — query `filters[duedate]` · `filters_d_tasktypeid` — query `filters[d_tasktypeid]` · `filters_userid` — query `filters[userid]` · `filters_due_after` — query `filters[due_after]` · `fitlers_due_before` — query `Fitlers[due_before]` · `filters_duedate_range` — query `filters[duedate_range]` · `filters_assignee_userid` — query `filters[assignee_userid]` · `filters_outcome_id` — query `filters[outcome_id]`
- **Returns (parsed)**: `DealTasksResponse`
- **Returns (raw)**: `ApiResult[DealTasksResponse, ListAllTasksErrorBody]`
- **Error**: `ListAllTasksErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealTasksResponse` | `activecampaign/models/deal_tasks_response.py` |
| `ListAllTasksErrorBody` | `activecampaign/errors/list_all_tasks_error.py` |

### client.deals.move_deal_tasks_to_another_deal_task_type

- **Route**: `PUT /dealTasktypes/{id}/dealTasks`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def move_deal_tasks_to_another_deal_task_type(id_: int, *, body: DealTasktypesDealTasksRequest | DealTasktypesDealTasksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DealTasktypesDealTasksResponse`
- **Returns (raw)**: `ApiResult[DealTasktypesDealTasksResponse, MoveDealTasksToAnotherDealTaskTypeErrorBody]`
- **Error**: `MoveDealTasksToAnotherDealTaskTypeErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealTasktypesDealTasksRequest` | `activecampaign/models/deal_tasktypes_deal_tasks_request.py` |
| `DealTasktypesDealTasksRequestDict` | `activecampaign/models/deal_tasktypes_deal_tasks_request.py` |
| `DealTasktypesDealTasksResponse` | `activecampaign/models/deal_tasktypes_deal_tasks_response.py` |
| `MoveDealTasksToAnotherDealTaskTypeErrorBody` | `activecampaign/errors/move_deal_tasks_to_another_deal_task_type_error.py` |

### client.deals.move_deals_to_another_deal_stage

- **Route**: `PUT /dealStages/{id}/deals`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def move_deals_to_another_deal_stage(id_: int, *, body: DealStagesDealsRequest | DealStagesDealsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DealStagesDealsResponse`
- **Returns (raw)**: `ApiResult[DealStagesDealsResponse, MoveDealsToAnotherDealStageErrorBody]`
- **Error**: `MoveDealsToAnotherDealStageErrorBody` — **Case A (typed)**
- **Error arms**: `DealStagesDeals422ErrorMoveDealsToAnotherDealStage` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealStagesDealsRequest` | `activecampaign/models/deal_stages_deals_request.py` |
| `DealStagesDealsRequestDict` | `activecampaign/models/deal_stages_deals_request.py` |
| `DealStagesDealsResponse` | `activecampaign/models/deal_stages_deals_response.py` |
| `MoveDealsToAnotherDealStageErrorBody` | `activecampaign/errors/move_deals_to_another_deal_stage_error.py` |
| `DealStagesDeals422ErrorMoveDealsToAnotherDealStage` | `activecampaign/models/deal_stages_deals422_error_move_deals_to_another_deal_stage.py` |

### client.deals.retrieve_a_custom_deal_field_meta

- **Route**: `GET /dealCustomFieldMeta/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_custom_deal_field_meta(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DealCustomFieldMetaResponse`
- **Returns (raw)**: `ApiResult[DealCustomFieldMetaResponse, RetrieveACustomDealFieldMetaErrorBody]`
- **Error**: `RetrieveACustomDealFieldMetaErrorBody` — **Case A (typed)**
- **Error arms**: `DealCustomFieldMeta404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealCustomFieldMetaResponse` | `activecampaign/models/deal_custom_field_meta_response.py` |
| `RetrieveACustomDealFieldMetaErrorBody` | `activecampaign/errors/retrieve_a_custom_deal_field_meta_error.py` |
| `DealCustomFieldMeta404ErrorModel` | `activecampaign/models/deal_custom_field_meta404_error_model.py` |

### client.deals.retrieve_a_custom_deal_field_value

- **Route**: `GET /dealCustomFieldData/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_custom_deal_field_value(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DealCustomFieldDataResponse`
- **Returns (raw)**: `ApiResult[DealCustomFieldDataResponse, RetrieveACustomDealFieldValueErrorBody]`
- **Error**: `RetrieveACustomDealFieldValueErrorBody` — **Case A (typed)**
- **Error arms**: `DealCustomFieldData404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealCustomFieldDataResponse` | `activecampaign/models/deal_custom_field_data_response.py` |
| `RetrieveACustomDealFieldValueErrorBody` | `activecampaign/errors/retrieve_a_custom_deal_field_value_error.py` |
| `DealCustomFieldData404ErrorModel` | `activecampaign/models/deal_custom_field_data404_error_model.py` |

### client.deals.retrieve_a_deal

- **Route**: `GET /deals/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_deal(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DealsResponseRetrieveADeal`
- **Returns (raw)**: `ApiResult[DealsResponseRetrieveADeal, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DealsResponseRetrieveADeal` | `activecampaign/models/deals_response_retrieve_a_deal.py` |

### client.deals.retrieve_a_deal_stage

- **Route**: `GET /dealStages/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_deal_stage(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DealStagesResponseRetrieveADealStage`
- **Returns (raw)**: `ApiResult[DealStagesResponseRetrieveADealStage, RetrieveADealStageErrorBody]`
- **Error**: `RetrieveADealStageErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealStagesResponseRetrieveADealStage` | `activecampaign/models/deal_stages_response_retrieve_a_deal_stage.py` |
| `RetrieveADealStageErrorBody` | `activecampaign/errors/retrieve_a_deal_stage_error.py` |

### client.deals.retrieve_a_deal_task_type

- **Route**: `GET /dealTasktypes/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_deal_task_type(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DealTasktypesResponse`
- **Returns (raw)**: `ApiResult[DealTasktypesResponse, RetrieveADealTaskTypeErrorBody]`
- **Error**: `RetrieveADealTaskTypeErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealTasktypesResponse` | `activecampaign/models/deal_tasktypes_response.py` |
| `RetrieveADealTaskTypeErrorBody` | `activecampaign/errors/retrieve_a_deal_task_type_error.py` |

### client.deals.retrieve_a_pipeline

- **Route**: `GET /dealGroups/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_pipeline(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DealGroupsResponseRetrieveAPipeline`
- **Returns (raw)**: `ApiResult[DealGroupsResponseRetrieveAPipeline, RetrieveAPipelineErrorBody]`
- **Error**: `RetrieveAPipelineErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealGroupsResponseRetrieveAPipeline` | `activecampaign/models/deal_groups_response_retrieve_a_pipeline.py` |
| `RetrieveAPipelineErrorBody` | `activecampaign/errors/retrieve_a_pipeline_error.py` |

### client.deals.retrieve_all_custom_deal_field_meta

- **Route**: `GET /dealCustomFieldMeta`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_all_custom_deal_field_meta(*, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query
- **Returns (parsed)**: `DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta`
- **Returns (raw)**: `ApiResult[DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta` | `activecampaign/models/deal_custom_field_meta_response_retrieve_all_custom_deal_field_meta.py` |

### client.deals.retrieve_inaccessible_pipelines_by_user

- **Route**: `GET /dealGroup/get_inaccessible_deal_groups`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_inaccessible_pipelines_by_user(deal_ids: list[int], user_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `deal_ids`, `user_id`
- **Params**: `deal_ids` — query `dealIds[]` · `user_id` — query `userId`
- **Returns (parsed)**: `DealGroupGetInaccessibleDealGroupsResponse`
- **Returns (raw)**: `ApiResult[DealGroupGetInaccessibleDealGroupsResponse, RetrieveInaccessiblePipelinesByUserErrorBody]`
- **Error**: `RetrieveInaccessiblePipelinesByUserErrorBody` — **Case A (typed)**
- **Error arms**: `DealGroupGetInaccessibleDealGroups422ErrorRetrieveInaccessiblePipelinesByUser` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealGroupGetInaccessibleDealGroupsResponse` | `activecampaign/models/deal_group_get_inaccessible_deal_groups_response.py` |
| `RetrieveInaccessiblePipelinesByUserErrorBody` | `activecampaign/errors/retrieve_inaccessible_pipelines_by_user_error.py` |
| `DealGroupGetInaccessibleDealGroups422ErrorRetrieveInaccessiblePipelinesByUser` | `activecampaign/models/deal_group_get_inaccessible_deal_groups422_error_retrieve_inaccessible_pipelines_by_user.py` |

### client.deals.update_a_custom_deal_field_meta

- **Route**: `PUT /dealCustomFieldMeta/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_custom_deal_field_meta(id_: int, *, body: DealCustomFieldMetaRequestUpdateACustomDealFieldMeta | DealCustomFieldMetaRequestUpdateACustomDealFieldMetaDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DealCustomFieldMetaResponse`
- **Returns (raw)**: `ApiResult[DealCustomFieldMetaResponse, UpdateACustomDealFieldMetaErrorBody]`
- **Error**: `UpdateACustomDealFieldMetaErrorBody` — **Case A (typed)**
- **Error arms**: `DealCustomFieldMeta404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealCustomFieldMetaRequestUpdateACustomDealFieldMeta` | `activecampaign/models/deal_custom_field_meta_request_update_a_custom_deal_field_meta.py` |
| `DealCustomFieldMetaRequestUpdateACustomDealFieldMetaDict` | `activecampaign/models/deal_custom_field_meta_request_update_a_custom_deal_field_meta.py` |
| `DealCustomFieldMetaResponse` | `activecampaign/models/deal_custom_field_meta_response.py` |
| `UpdateACustomDealFieldMetaErrorBody` | `activecampaign/errors/update_a_custom_deal_field_meta_error.py` |
| `DealCustomFieldMeta404ErrorModel` | `activecampaign/models/deal_custom_field_meta404_error_model.py` |

### client.deals.update_a_custom_deal_field_value

- **Route**: `PUT /dealCustomFieldData/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_custom_deal_field_value(id_: int, *, body: DealCustomFieldDataRequestUpdateACustomDealFieldValue | DealCustomFieldDataRequestUpdateACustomDealFieldValueDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DealCustomFieldDataResponse`
- **Returns (raw)**: `ApiResult[DealCustomFieldDataResponse, UpdateACustomDealFieldValueErrorBody]`
- **Error**: `UpdateACustomDealFieldValueErrorBody` — **Case A (typed)**
- **Error arms**: `DealCustomFieldData404ErrorModel` [404] · `DealCustomFieldData422ErrorUpdateACustomDealFieldValue` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealCustomFieldDataRequestUpdateACustomDealFieldValue` | `activecampaign/models/deal_custom_field_data_request_update_a_custom_deal_field_value.py` |
| `DealCustomFieldDataRequestUpdateACustomDealFieldValueDict` | `activecampaign/models/deal_custom_field_data_request_update_a_custom_deal_field_value.py` |
| `DealCustomFieldDataResponse` | `activecampaign/models/deal_custom_field_data_response.py` |
| `UpdateACustomDealFieldValueErrorBody` | `activecampaign/errors/update_a_custom_deal_field_value_error.py` |
| `DealCustomFieldData404ErrorModel` | `activecampaign/models/deal_custom_field_data404_error_model.py` |
| `DealCustomFieldData422ErrorUpdateACustomDealFieldValue` | `activecampaign/models/deal_custom_field_data422_error_update_a_custom_deal_field_value.py` |

### client.deals.update_a_deal_new

- **Route**: `PUT /deals/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_deal_new(id_: int, *, body: DealsRequestUpdateADealNew | DealsRequestUpdateADealNewDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, UpdateADealNewErrorBody]`
- **Error**: `UpdateADealNewErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealsRequestUpdateADealNew` | `activecampaign/models/deals_request_update_a_deal_new.py` |
| `DealsRequestUpdateADealNewDict` | `activecampaign/models/deals_request_update_a_deal_new.py` |
| `UpdateADealNewErrorBody` | `activecampaign/errors/update_a_deal_new_error.py` |

### client.deals.update_a_deal_note

- **Route**: `PUT /deals/{id}/notes/{noteId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_deal_note(id_: str, note_id: str, *, body: DealsNotesRequestUpdateADealNote | DealsNotesRequestUpdateADealNoteDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `note_id`
- **Params**: `id_` — path `id` · `note_id` — path `noteId` · `body` — JSON body
- **Returns (parsed)**: `DealsNotesResponseUpdateADealNote`
- **Returns (raw)**: `ApiResult[DealsNotesResponseUpdateADealNote, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `DealsNotesRequestUpdateADealNote` | `activecampaign/models/deals_notes_request_update_a_deal_note.py` |
| `DealsNotesRequestUpdateADealNoteDict` | `activecampaign/models/deals_notes_request_update_a_deal_note.py` |
| `DealsNotesResponseUpdateADealNote` | `activecampaign/models/deals_notes_response_update_a_deal_note.py` |

### client.deals.update_a_deal_stage

- **Route**: `PUT /dealStages/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_deal_stage(id_: int, *, reorder: int | None = None, body: DealStagesRequestUpdateADealStage | DealStagesRequestUpdateADealStageDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `reorder` — query · `body` — JSON body
- **Returns (parsed)**: `DealStagesResponse`
- **Returns (raw)**: `ApiResult[DealStagesResponse, UpdateADealStageErrorBody]`
- **Error**: `UpdateADealStageErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealStagesRequestUpdateADealStage` | `activecampaign/models/deal_stages_request_update_a_deal_stage.py` |
| `DealStagesRequestUpdateADealStageDict` | `activecampaign/models/deal_stages_request_update_a_deal_stage.py` |
| `DealStagesResponse` | `activecampaign/models/deal_stages_response.py` |
| `UpdateADealStageErrorBody` | `activecampaign/errors/update_a_deal_stage_error.py` |

### client.deals.update_a_deal_task_type

- **Route**: `PUT /dealTasktypes/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_deal_task_type(id_: int, *, body: DealTasktypesRequestUpdateADealTaskType | DealTasktypesRequestUpdateADealTaskTypeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DealTasktypesResponse`
- **Returns (raw)**: `ApiResult[DealTasktypesResponse, UpdateADealTaskTypeErrorBody]`
- **Error**: `UpdateADealTaskTypeErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealTasktypesRequestUpdateADealTaskType` | `activecampaign/models/deal_tasktypes_request_update_a_deal_task_type.py` |
| `DealTasktypesRequestUpdateADealTaskTypeDict` | `activecampaign/models/deal_tasktypes_request_update_a_deal_task_type.py` |
| `DealTasktypesResponse` | `activecampaign/models/deal_tasktypes_response.py` |
| `UpdateADealTaskTypeErrorBody` | `activecampaign/errors/update_a_deal_task_type_error.py` |

### client.deals.update_a_pipeline

- **Route**: `PUT /dealGroups/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_pipeline(id_: int, *, body: DealGroupsRequestUpdateAPipeline | DealGroupsRequestUpdateAPipelineDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DealGroupsResponseUpdateAPipeline`
- **Returns (raw)**: `ApiResult[DealGroupsResponseUpdateAPipeline, UpdateAPipelineErrorBody]`
- **Error**: `UpdateAPipelineErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealGroupsRequestUpdateAPipeline` | `activecampaign/models/deal_groups_request_update_a_pipeline.py` |
| `DealGroupsRequestUpdateAPipelineDict` | `activecampaign/models/deal_groups_request_update_a_pipeline.py` |
| `DealGroupsResponseUpdateAPipeline` | `activecampaign/models/deal_groups_response_update_a_pipeline.py` |
| `UpdateAPipelineErrorBody` | `activecampaign/errors/update_a_pipeline_error.py` |

### client.deals.update_task

- **Route**: `PUT /dealTasks/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_task(id_: int, *, body: DealTasksRequestUpdateTask | DealTasksRequestUpdateTaskDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, UpdateTaskErrorBody]`
- **Error**: `UpdateTaskErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DealTasksRequestUpdateTask` | `activecampaign/models/deal_tasks_request_update_task.py` |
| `DealTasksRequestUpdateTaskDict` | `activecampaign/models/deal_tasks_request_update_task.py` |
| `UpdateTaskErrorBody` | `activecampaign/errors/update_task_error.py` |


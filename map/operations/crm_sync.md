<!-- Generated file — do not edit; regenerated with the SDK. -->

# CrmSync — operations

Accessor: `client.crm_sync` · Source: `activecampaign/apis/crm_sync.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.crm_sync.get_crm_sync_get_pipeline_sync_config

- **Route**: `GET /api/crm-sync/v1/pipelines/{pipeline_id}/sync`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_crm_sync_get_pipeline_sync_config(pipeline_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `pipeline_id`
- **Params**: `pipeline_id` — path
- **Returns (parsed)**: `PipelineSyncConfigResponse`
- **Returns (raw)**: `ApiResult[PipelineSyncConfigResponse, GetCrmSyncGetPipelineSyncConfigErrorBody]`
- **Error**: `GetCrmSyncGetPipelineSyncConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400] · `Any` [401] · `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `PipelineSyncConfigResponse` | `activecampaign/models/pipeline_sync_config_response.py` |
| `GetCrmSyncGetPipelineSyncConfigErrorBody` | `activecampaign/errors/get_crm_sync_get_pipeline_sync_config_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.crm_sync.get_crm_sync_list_pipelines

- **Route**: `GET /api/crm-sync/v1/pipelines`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_crm_sync_list_pipelines(*, search: str | None = None, page: int | None = 1, limit: int | None = 10, sort_by: SortByPartnersCrmSyncApiOrStr | None = SortByPartnersCrmSyncApi.PIPELINE_NAME, sort_direction: SortDirectionOrStr | None = SortDirection.ASC, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `search` — query · `page` — query · `limit` — query · `sort_by` — query · `sort_direction` — query
- **Returns (parsed)**: `PipelineListResponse`
- **Returns (raw)**: `ApiResult[PipelineListResponse, GetCrmSyncListPipelinesErrorBody]`
- **Error**: `GetCrmSyncListPipelinesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByPartnersCrmSyncApiOrStr` | `activecampaign/models/enums/sort_by_partners_crm_sync_api.py` |
| `SortDirectionOrStr` | `activecampaign/models/enums/sort_direction.py` |
| `PipelineListResponse` | `activecampaign/models/pipeline_list_response.py` |
| `GetCrmSyncListPipelinesErrorBody` | `activecampaign/errors/get_crm_sync_list_pipelines_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.crm_sync.put_crm_sync_put_pipeline_sync_config

- **Route**: `PUT /api/crm-sync/v1/pipelines/{pipeline_id}/sync`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def put_crm_sync_put_pipeline_sync_config(pipeline_id: int, body: UpsertPipelineSyncRequest | UpsertPipelineSyncRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `pipeline_id`, `body`
- **Params**: `pipeline_id` — path · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutCrmSyncPutPipelineSyncConfigErrorBody]`
- **Error**: `PutCrmSyncPutPipelineSyncConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400] · `Any` [401] · `RawError` [404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `UpsertPipelineSyncRequest` | `activecampaign/models/upsert_pipeline_sync_request.py` |
| `UpsertPipelineSyncRequestDict` | `activecampaign/models/upsert_pipeline_sync_request.py` |
| `PutCrmSyncPutPipelineSyncConfigErrorBody` | `activecampaign/errors/put_crm_sync_put_pipeline_sync_config_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |


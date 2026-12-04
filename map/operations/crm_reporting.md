<!-- Generated file — do not edit; regenerated with the SDK. -->

# CrmReporting — operations

Accessor: `client.crm_reporting` · Source: `activecampaign/apis/crm_reporting.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.crm_reporting.get_crm_reporting_list_pipelines

- **Route**: `GET /api/crm-reporting/v1/pipelines`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_crm_reporting_list_pipelines(start_date: Date, end_date: Date, *, timezone: str | None = "UTC", search: str | None = None, page: int | None = 1, limit: int | None = 10, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_date`, `end_date`
- **Params**: `start_date` — query · `end_date` — query · `timezone` — query · `search` — query · `page` — query · `limit` — query
- **Returns (parsed)**: `PipelinesListResponse`
- **Returns (raw)**: `ApiResult[PipelinesListResponse, GetCrmReportingListPipelinesErrorBody]`
- **Error**: `GetCrmReportingListPipelinesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PipelinesListResponse` | `activecampaign/models/pipelines_list_response.py` |
| `GetCrmReportingListPipelinesErrorBody` | `activecampaign/errors/get_crm_reporting_list_pipelines_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.crm_reporting.get_crm_reporting_pipelines_summary

- **Route**: `GET /api/crm-reporting/v1/pipelines/summary`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_crm_reporting_pipelines_summary(start_date: Date, end_date: Date, *, timezone: str | None = "UTC", search: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_date`, `end_date`
- **Params**: `start_date` — query · `end_date` — query · `timezone` — query · `search` — query
- **Returns (parsed)**: `PipelinesSummaryResponse`
- **Returns (raw)**: `ApiResult[PipelinesSummaryResponse, GetCrmReportingPipelinesSummaryErrorBody]`
- **Error**: `GetCrmReportingPipelinesSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PipelinesSummaryResponse` | `activecampaign/models/pipelines_summary_response.py` |
| `GetCrmReportingPipelinesSummaryErrorBody` | `activecampaign/errors/get_crm_reporting_pipelines_summary_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |


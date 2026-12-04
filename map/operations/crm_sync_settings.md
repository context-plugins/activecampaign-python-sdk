<!-- Generated file — do not edit; regenerated with the SDK. -->

# CrmSyncSettings — operations

Accessor: `client.crm_sync_settings` · Source: `activecampaign/apis/crm_sync_settings.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.crm_sync_settings.get_crm_sync_settings_get

- **Route**: `GET /api/crm-sync/v1/settings`
- **Auth**: `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_crm_sync_settings_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `SettingsResponse`
- **Returns (raw)**: `ApiResult[SettingsResponse, GetCrmSyncSettingsGetErrorBody]`
- **Error**: `GetCrmSyncSettingsGetErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SettingsResponse` | `activecampaign/models/settings_response.py` |
| `GetCrmSyncSettingsGetErrorBody` | `activecampaign/errors/get_crm_sync_settings_get_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.crm_sync_settings.put_crm_sync_settings_update

- **Route**: `PUT /api/crm-sync/v1/settings`
- **Auth**: `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def put_crm_sync_settings_update(body: UpdateSettingsRequest | UpdateSettingsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SettingsResponse`
- **Returns (raw)**: `ApiResult[SettingsResponse, PutCrmSyncSettingsUpdateErrorBody]`
- **Error**: `PutCrmSyncSettingsUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404, 422] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateSettingsRequest` | `activecampaign/models/update_settings_request.py` |
| `UpdateSettingsRequestDict` | `activecampaign/models/update_settings_request.py` |
| `SettingsResponse` | `activecampaign/models/settings_response.py` |
| `PutCrmSyncSettingsUpdateErrorBody` | `activecampaign/errors/put_crm_sync_settings_update_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |


<!-- Generated file — do not edit; regenerated with the SDK. -->

# ChildAccountSnapshots — operations

Accessor: `client.child_account_snapshots` · Source: `activecampaign/apis/child_account_snapshots.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.child_account_snapshots.delete_child_account_snapshots_delete_snapshot

- **Route**: `DELETE /api/child-account-snapshots/v1/{snapshotId}`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def delete_child_account_snapshots_delete_snapshot(snapshot_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `snapshot_id`
- **Params**: `snapshot_id` — path `snapshotId`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteChildAccountSnapshotsDeleteSnapshotErrorBody]`
- **Error**: `DeleteChildAccountSnapshotsDeleteSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteChildAccountSnapshotsDeleteSnapshotErrorBody` | `activecampaign/errors/delete_child_account_snapshots_delete_snapshot_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.child_account_snapshots.get_child_account_snapshots_get_list

- **Route**: `GET /api/child-account-snapshots/v1/status`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_child_account_snapshots_get_list(*, status: str | None = None, page: int | None = 1, per_page: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `page` — query · `per_page` — query
- **Returns (parsed)**: `AccountCloningStatusListResponse`
- **Returns (raw)**: `ApiResult[AccountCloningStatusListResponse, GetChildAccountSnapshotsGetListErrorBody]`
- **Error**: `GetChildAccountSnapshotsGetListErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountCloningStatusListResponse` | `activecampaign/models/account_cloning_status_list_response.py` |
| `GetChildAccountSnapshotsGetListErrorBody` | `activecampaign/errors/get_child_account_snapshots_get_list_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.child_account_snapshots.get_child_account_snapshots_list_snapshot_by_reseller

- **Route**: `GET /api/child-account-snapshots/v1/`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_child_account_snapshots_list_snapshot_by_reseller(*, next_cursor: str | None = "", limit: int | None = 25, name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_cursor` — query · `limit` — query · `name` — query
- **Returns (parsed)**: `Am2GetSnapshotsResponse`
- **Returns (raw)**: `ApiResult[Am2GetSnapshotsResponse, GetChildAccountSnapshotsListSnapshotByResellerErrorBody]`
- **Error**: `GetChildAccountSnapshotsListSnapshotByResellerErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Am2GetSnapshotsResponse` | `activecampaign/models/am2_get_snapshots_response.py` |
| `GetChildAccountSnapshotsListSnapshotByResellerErrorBody` | `activecampaign/errors/get_child_account_snapshots_list_snapshot_by_reseller_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.child_account_snapshots.post_child_account_snapshots_create_snapshot

- **Route**: `POST /api/child-account-snapshots/v1/`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def post_child_account_snapshots_create_snapshot(body: Am2CreateSnapshotRequest | Am2CreateSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PostChildAccountSnapshotsCreateSnapshotErrorBody]`
- **Error**: `PostChildAccountSnapshotsCreateSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404, 422] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Am2CreateSnapshotRequest` | `activecampaign/models/am2_create_snapshot_request.py` |
| `Am2CreateSnapshotRequestDict` | `activecampaign/models/am2_create_snapshot_request.py` |
| `PostChildAccountSnapshotsCreateSnapshotErrorBody` | `activecampaign/errors/post_child_account_snapshots_create_snapshot_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |


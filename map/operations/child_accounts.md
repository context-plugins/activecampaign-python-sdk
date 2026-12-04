<!-- Generated file — do not edit; regenerated with the SDK. -->

# ChildAccounts — operations

Accessor: `client.child_accounts` · Source: `activecampaign/apis/child_accounts.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.child_accounts.get_child_accounts_get_for_snapshots

- **Route**: `GET /api/child-accounts/v1/snapshots`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_child_accounts_get_for_snapshots(*, sort_by: str | None = None, sort_direction: SortDirectionOrStr | None = None, search: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `sort_by` — query · `sort_direction` — query · `search` — query
- **Returns (parsed)**: `ListAccountForSnapshotResponse`
- **Returns (raw)**: `ApiResult[ListAccountForSnapshotResponse, GetChildAccountsGetForSnapshotsErrorBody]`
- **Error**: `GetChildAccountsGetForSnapshotsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404, 503] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortDirectionOrStr` | `activecampaign/models/enums/sort_direction.py` |
| `ListAccountForSnapshotResponse` | `activecampaign/models/list_account_for_snapshot_response.py` |
| `GetChildAccountsGetForSnapshotsErrorBody` | `activecampaign/errors/get_child_accounts_get_for_snapshots_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.child_accounts.get_child_accounts_get_list

- **Route**: `GET /api/child-accounts/v1/`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_child_accounts_get_list(*, search: str | None = None, id_: int | None = None, page: int | None = 1, limit: int | None = 20, is_archived: bool | None = None, sort_by: SortByOrStr | None = SortBy.UPDATED_AT, sort_direction: SortDirectionOrStr | None = SortDirection.DESC, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `search` — query · `id_` — query `id` · `page` — query · `limit` — query · `is_archived` — query · `sort_by` — query · `sort_direction` — query
- **Returns (parsed)**: `ChildAccountListResponse`
- **Returns (raw)**: `ApiResult[ChildAccountListResponse, GetChildAccountsGetListErrorBody]`
- **Error**: `GetChildAccountsGetListErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByOrStr` | `activecampaign/models/enums/sort_by.py` |
| `SortDirectionOrStr` | `activecampaign/models/enums/sort_direction.py` |
| `ChildAccountListResponse` | `activecampaign/models/child_account_list_response.py` |
| `GetChildAccountsGetListErrorBody` | `activecampaign/errors/get_child_accounts_get_list_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.child_accounts.post_child_accounts_create

- **Route**: `POST /api/child-accounts/v1/`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def post_child_accounts_create(body: CreateAccountRequest | CreateAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PostChildAccountsCreateErrorBody]`
- **Error**: `PostChildAccountsCreateErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404, 422] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateAccountRequest` | `activecampaign/models/create_account_request.py` |
| `CreateAccountRequestDict` | `activecampaign/models/create_account_request.py` |
| `PostChildAccountsCreateErrorBody` | `activecampaign/errors/post_child_accounts_create_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |


<!-- Generated file — do not edit; regenerated with the SDK. -->

# Broadcasts — operations

Accessor: `client.broadcasts` · Source: `activecampaign/apis/broadcasts.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.broadcasts.create_broadcast

- **Route**: `POST /sms/broadcasts`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def create_broadcast(body: BroadcastCreateRequest | BroadcastCreateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BroadcastMessage`
- **Returns (raw)**: `ApiResult[BroadcastMessage, CreateBroadcastErrorBody]`
- **Error**: `CreateBroadcastErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `BroadcastCreateRequest` | `activecampaign/models/broadcast_create_request.py` |
| `BroadcastCreateRequestDict` | `activecampaign/models/broadcast_create_request.py` |
| `BroadcastMessage` | `activecampaign/models/broadcast_message.py` |
| `CreateBroadcastErrorBody` | `activecampaign/errors/create_broadcast_error.py` |

### client.broadcasts.delete_broadcast

- **Route**: `DELETE /sms/broadcasts/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_broadcast(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `BroadcastMessage`
- **Returns (raw)**: `ApiResult[BroadcastMessage, DeleteBroadcastErrorBody]`
- **Error**: `DeleteBroadcastErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `BroadcastMessage` | `activecampaign/models/broadcast_message.py` |
| `DeleteBroadcastErrorBody` | `activecampaign/errors/delete_broadcast_error.py` |

### client.broadcasts.get_broadcast

- **Route**: `GET /sms/broadcasts/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_broadcast(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `BroadcastMessage`
- **Returns (raw)**: `ApiResult[BroadcastMessage, GetBroadcastErrorBody]`
- **Error**: `GetBroadcastErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `BroadcastMessage` | `activecampaign/models/broadcast_message.py` |
| `GetBroadcastErrorBody` | `activecampaign/errors/get_broadcast_error.py` |

### client.broadcasts.list_broadcast_lists

- **Route**: `GET /sms/lists`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def list_broadcast_lists(*, offset: int | None = 0, limit: int | None = 20, filters_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `offset` — query · `limit` — query · `filters_name` — query `filters[name]`
- **Returns (parsed)**: `BroadcastListsResponse`
- **Returns (raw)**: `ApiResult[BroadcastListsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `BroadcastListsResponse` | `activecampaign/models/broadcast_lists_response.py` |

### client.broadcasts.list_broadcasts

- **Route**: `GET /sms/broadcasts`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def list_broadcasts(*, offset: int | None = 0, limit: int | None = 20, filters_name: str | None = None, filters_status: FiltersStatusOrStr | None = None, filters_type: str | None = None, orders_field: OrdersFieldOrStr | None = None, start_date: Date | None = None, end_date: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `offset` — query · `limit` — query · `filters_name` — query `filters[name]` · `filters_status` — query `filters[status]` · `filters_type` — query `filters[type]` · `orders_field` — query `orders[field]` · `start_date` — query · `end_date` — query
- **Returns (parsed)**: `BroadcastListResponse`
- **Returns (raw)**: `ApiResult[BroadcastListResponse, ListBroadcastsErrorBody]`
- **Error**: `ListBroadcastsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [403, anything unmapped]

| Type | Source |
| --- | --- |
| `FiltersStatusOrStr` | `activecampaign/models/enums/filters_status.py` |
| `OrdersFieldOrStr` | `activecampaign/models/enums/orders_field.py` |
| `BroadcastListResponse` | `activecampaign/models/broadcast_list_response.py` |
| `ListBroadcastsErrorBody` | `activecampaign/errors/list_broadcasts_error.py` |

### client.broadcasts.update_broadcast

- **Route**: `PUT /sms/broadcasts/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_broadcast(id_: int, body: BroadcastUpdateRequest | BroadcastUpdateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `BroadcastMessage`
- **Returns (raw)**: `ApiResult[BroadcastMessage, UpdateBroadcastErrorBody]`
- **Error**: `UpdateBroadcastErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `BroadcastUpdateRequest` | `activecampaign/models/broadcast_update_request.py` |
| `BroadcastUpdateRequestDict` | `activecampaign/models/broadcast_update_request.py` |
| `BroadcastMessage` | `activecampaign/models/broadcast_message.py` |
| `UpdateBroadcastErrorBody` | `activecampaign/errors/update_broadcast_error.py` |


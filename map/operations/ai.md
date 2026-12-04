<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ai — operations

Accessor: `client.ai` · Source: `activecampaign/apis/ai.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ai.create_ai_broadcast

- **Route**: `POST /sms/broadcasts/ai`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def create_ai_broadcast(body: AiBroadcastRequest | AiBroadcastRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AiBroadcastResponse`
- **Returns (raw)**: `ApiResult[AiBroadcastResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AiBroadcastRequest` | `activecampaign/models/ai_broadcast_request.py` |
| `AiBroadcastRequestDict` | `activecampaign/models/ai_broadcast_request.py` |
| `AiBroadcastResponse` | `activecampaign/models/ai_broadcast_response.py` |

### client.ai.get_ai_broadcast_status

- **Route**: `GET /sms/broadcasts/ai/{Id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_ai_broadcast_status(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `AiBroadcastStatus`
- **Returns (raw)**: `ApiResult[AiBroadcastStatus, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AiBroadcastStatus` | `activecampaign/models/ai_broadcast_status.py` |

### client.ai.update_ai_broadcast

- **Route**: `PUT /sms/broadcasts/ai`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_ai_broadcast(body: AiBroadcastUpdateRequest | AiBroadcastUpdateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AiBroadcastResponse`
- **Returns (raw)**: `ApiResult[AiBroadcastResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `AiBroadcastUpdateRequest` | `activecampaign/models/ai_broadcast_update_request.py` |
| `AiBroadcastUpdateRequestDict` | `activecampaign/models/ai_broadcast_update_request.py` |
| `AiBroadcastResponse` | `activecampaign/models/ai_broadcast_response.py` |


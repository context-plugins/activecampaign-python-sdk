<!-- Generated file — do not edit; regenerated with the SDK. -->

# Failures — operations

Accessor: `client.failures` · Source: `activecampaign/apis/failures.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.failures.get_broadcast_failures

- **Route**: `GET /sms/broadcasts/metrics/{broadcastId}/failures`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_broadcast_failures(broadcast_id: int, *, start_date: Date | None = None, end_date: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `broadcast_id`
- **Params**: `broadcast_id` — path `broadcastId` · `start_date` — query · `end_date` — query
- **Returns (parsed)**: `FailureDetailsResponse`
- **Returns (raw)**: `ApiResult[FailureDetailsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `FailureDetailsResponse` | `activecampaign/models/failure_details_response.py` |


<!-- Generated file — do not edit; regenerated with the SDK. -->

# Event — operations

Accessor: `client.event` · Source: `activecampaign/apis/event.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.event.track_event

- **Route**: `POST /event`
- **Server**: `default_trackcmp_event_api`
- **Signature**: `def track_event(*, body: EventRequest | EventRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `EventResponse`
- **Returns (raw)**: `ApiResult[EventResponse, TrackEventErrorBody]`
- **Error**: `TrackEventErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventRequest` | `activecampaign/models/event_request.py` |
| `EventRequestDict` | `activecampaign/models/event_request.py` |
| `EventResponse` | `activecampaign/models/event_response.py` |
| `TrackEventErrorBody` | `activecampaign/errors/track_event_error.py` |


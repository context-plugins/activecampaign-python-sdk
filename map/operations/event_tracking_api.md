<!-- Generated file — do not edit; regenerated with the SDK. -->

# EventTrackingApi — operations

Accessor: `client.event_tracking_api` · Source: `activecampaign/apis/event_tracking_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.event_tracking_api.create_a_new_event_name_only

- **Route**: `POST /eventTrackingEvents`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_new_event_name_only(*, body: EventTrackingEventsRequest | EventTrackingEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `EventTrackingEventsResponse`
- **Returns (raw)**: `ApiResult[EventTrackingEventsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `EventTrackingEventsRequest` | `activecampaign/models/event_tracking_events_request.py` |
| `EventTrackingEventsRequestDict` | `activecampaign/models/event_tracking_events_request.py` |
| `EventTrackingEventsResponse` | `activecampaign/models/event_tracking_events_response.py` |

### client.event_tracking_api.enable_disable_event_tracking

- **Route**: `PUT /eventTracking`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def enable_disable_event_tracking(*, body: EventTrackingRequest | EventTrackingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, EnableDisableEventTrackingErrorBody]`
- **Error**: `EnableDisableEventTrackingErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventTrackingRequest` | `activecampaign/models/event_tracking_request.py` |
| `EventTrackingRequestDict` | `activecampaign/models/event_tracking_request.py` |
| `EnableDisableEventTrackingErrorBody` | `activecampaign/errors/enable_disable_event_tracking_error.py` |

### client.event_tracking_api.list_all_event_types

- **Route**: `GET /eventTrackingEvents`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_event_types(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, ListAllEventTypesErrorBody]`
- **Error**: `ListAllEventTypesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAllEventTypesErrorBody` | `activecampaign/errors/list_all_event_types_error.py` |

### client.event_tracking_api.remove_event_name_only

- **Route**: `DELETE /eventTrackingEvents/{eventName}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def remove_event_name_only(event_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_name`
- **Params**: `event_name` — path `eventName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RemoveEventNameOnlyErrorBody]`
- **Error**: `RemoveEventNameOnlyErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RemoveEventNameOnlyErrorBody` | `activecampaign/errors/remove_event_name_only_error.py` |

### client.event_tracking_api.retrieve_event_tracking_status

- **Route**: `GET /eventTracking`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_event_tracking_status(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**


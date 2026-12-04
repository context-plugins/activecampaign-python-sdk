<!-- Generated file — do not edit; regenerated with the SDK. -->

# Segments — operations

Accessor: `client.segments` · Source: `activecampaign/apis/segments.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.segments.create_segment

- **Route**: `POST /segmentsV2`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def create_segment(body: RootSuccessDo | RootSuccessDoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RootSuccessDo`
- **Returns (raw)**: `ApiResult[RootSuccessDo, CreateSegmentErrorBody]`
- **Error**: `CreateSegmentErrorBody` — **Case A (typed)**
- **Error arms**: `RootErrorDo` [400] · `RawError` [401, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `RootSuccessDo` | `activecampaign/models/root_success_do.py` |
| `RootSuccessDoDict` | `activecampaign/models/root_success_do.py` |
| `CreateSegmentErrorBody` | `activecampaign/errors/create_segment_error.py` |
| `RootErrorDo` | `activecampaign/models/root_error_do.py` |

### client.segments.delete_segment

- **Route**: `DELETE /segmentsV2/{segmentId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_segment(segment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`
- **Params**: `segment_id` — path `segmentId`
- **Returns (parsed)**: `RootSuccessDo`
- **Returns (raw)**: `ApiResult[RootSuccessDo, DeleteSegmentErrorBody]`
- **Error**: `DeleteSegmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `RootSuccessDo` | `activecampaign/models/root_success_do.py` |
| `DeleteSegmentErrorBody` | `activecampaign/errors/delete_segment_error.py` |

### client.segments.get_segment_historic

- **Route**: `GET /segmentsV2/{segmentId}/createdDate/{timestamp}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_segment_historic(segment_id: str, timestamp: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`, `timestamp`
- **Params**: `segment_id` — path `segmentId` · `timestamp` — path
- **Returns (parsed)**: `RootSuccessDo`
- **Returns (raw)**: `ApiResult[RootSuccessDo, GetSegmentHistoricErrorBody]`
- **Error**: `GetSegmentHistoricErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `RootSuccessDo` | `activecampaign/models/root_success_do.py` |
| `GetSegmentHistoricErrorBody` | `activecampaign/errors/get_segment_historic_error.py` |

### client.segments.retrieve_segment

- **Route**: `GET /segmentsV2/{segmentId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def retrieve_segment(segment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`
- **Params**: `segment_id` — path `segmentId`
- **Returns (parsed)**: `RootSuccessDo`
- **Returns (raw)**: `ApiResult[RootSuccessDo, RetrieveSegmentErrorBody]`
- **Error**: `RetrieveSegmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `RootSuccessDo` | `activecampaign/models/root_success_do.py` |
| `RetrieveSegmentErrorBody` | `activecampaign/errors/retrieve_segment_error.py` |

### client.segments.segment_revert_to_history

- **Route**: `PUT /segmentsV2/{segmentId}/createdDate/{timestamp}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def segment_revert_to_history(segment_id: str, timestamp: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`, `timestamp`
- **Params**: `segment_id` — path `segmentId` · `timestamp` — path
- **Returns (parsed)**: `RootSuccessDo`
- **Returns (raw)**: `ApiResult[RootSuccessDo, SegmentRevertToHistoryErrorBody]`
- **Error**: `SegmentRevertToHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `RootSuccessDo` | `activecampaign/models/root_success_do.py` |
| `SegmentRevertToHistoryErrorBody` | `activecampaign/errors/segment_revert_to_history_error.py` |

### client.segments.update_segment

- **Route**: `PUT /segmentsV2/{segmentId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_segment(segment_id: str, body: RootSuccessDo | RootSuccessDoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`, `body`
- **Params**: `segment_id` — path `segmentId` · `body` — JSON body
- **Returns (parsed)**: `RootSuccessDo`
- **Returns (raw)**: `ApiResult[RootSuccessDo, UpdateSegmentErrorBody]`
- **Error**: `UpdateSegmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `RootSuccessDo` | `activecampaign/models/root_success_do.py` |
| `RootSuccessDoDict` | `activecampaign/models/root_success_do.py` |
| `UpdateSegmentErrorBody` | `activecampaign/errors/update_segment_error.py` |


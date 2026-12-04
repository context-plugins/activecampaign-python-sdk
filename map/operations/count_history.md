<!-- Generated file — do not edit; regenerated with the SDK. -->

# CountHistory — operations

Accessor: `client.count_history` · Source: `activecampaign/apis/count_history.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.count_history.get_count_history_by_segment_id

- **Route**: `GET /api/3/segmentsV2/{segmentId}/count-history`
- **Server**: `default_segments_count_history_api`
- **Signature**: `def get_count_history_by_segment_id(segment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`
- **Params**: `segment_id` — path `segmentId`
- **Returns (parsed)**: `SegmentCountHistoryResponseRootDo`
- **Returns (raw)**: `ApiResult[SegmentCountHistoryResponseRootDo, GetCountHistoryBySegmentIdErrorBody]`
- **Error**: `GetCountHistoryBySegmentIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponseRootDo` [400] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `SegmentCountHistoryResponseRootDo` | `activecampaign/models/segment_count_history_response_root_do.py` |
| `GetCountHistoryBySegmentIdErrorBody` | `activecampaign/errors/get_count_history_by_segment_id_error.py` |
| `ErrorResponseRootDo` | `activecampaign/models/error_response_root_do.py` |

### client.count_history.get_count_history_with_timestamp

- **Route**: `GET /api/3/segmentsV2/{segmentId}/count-history/{timestamp}`
- **Server**: `default_segments_count_history_api`
- **Signature**: `def get_count_history_with_timestamp(segment_id: str, timestamp: float, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`, `timestamp`
- **Params**: `segment_id` — path `segmentId` · `timestamp` — path
- **Returns (parsed)**: `SegmentCountHistoryResponseRootDo`
- **Returns (raw)**: `ApiResult[SegmentCountHistoryResponseRootDo, GetCountHistoryWithTimestampErrorBody]`
- **Error**: `GetCountHistoryWithTimestampErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponseRootDo` [400] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `SegmentCountHistoryResponseRootDo` | `activecampaign/models/segment_count_history_response_root_do.py` |
| `GetCountHistoryWithTimestampErrorBody` | `activecampaign/errors/get_count_history_with_timestamp_error.py` |
| `ErrorResponseRootDo` | `activecampaign/models/error_response_root_do.py` |


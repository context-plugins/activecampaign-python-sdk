<!-- Generated file — do not edit; regenerated with the SDK. -->

# MostRecentCountHistory — operations

Accessor: `client.most_recent_count_history` · Source: `activecampaign/apis/most_recent_count_history.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.most_recent_count_history.get_recent_count_history

- **Route**: `GET /api/3/segmentsV2/count-history`
- **Server**: `default_segments_count_history_api`
- **Signature**: `def get_recent_count_history(segment_ids: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_ids`
- **Params**: `segment_ids` — query `segmentIds`
- **Returns (parsed)**: `SegmentCountHistoryResponseRootDo`
- **Returns (raw)**: `ApiResult[SegmentCountHistoryResponseRootDo, GetRecentCountHistoryErrorBody]`
- **Error**: `GetRecentCountHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponseRootDo` [400] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `SegmentCountHistoryResponseRootDo` | `activecampaign/models/segment_count_history_response_root_do.py` |
| `GetRecentCountHistoryErrorBody` | `activecampaign/errors/get_recent_count_history_error.py` |
| `ErrorResponseRootDo` | `activecampaign/models/error_response_root_do.py` |


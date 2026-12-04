<!-- Generated file — do not edit; regenerated with the SDK. -->

# SavedSegmentSummaries — operations

Accessor: `client.saved_segment_summaries` · Source: `activecampaign/apis/saved_segment_summaries.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.saved_segment_summaries.get_saved_segment_summaries

- **Route**: `GET /audiences`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_saved_segment_summaries(*, page: int | None = None, page_size: int | None = 20, sort: SortSegmentsSavedSegmentSummariesApiOrStr | None = SortSegmentsSavedSegmentSummariesApi.UPDATED_DATE2, search: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page` — query · `page_size` — query · `sort` — query · `search` — query
- **Returns (parsed)**: `SegmentSummaryRootDoWithData`
- **Returns (raw)**: `ApiResult[SegmentSummaryRootDoWithData, GetSavedSegmentSummariesErrorBody]`
- **Error**: `GetSavedSegmentSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `SegmentSummaryRootDo` [400] · `RawError` [401, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `SortSegmentsSavedSegmentSummariesApiOrStr` | `activecampaign/models/enums/sort_segments_saved_segment_summaries_api.py` |
| `SegmentSummaryRootDoWithData` | `activecampaign/models/segment_summary_root_do_with_data.py` |
| `GetSavedSegmentSummariesErrorBody` | `activecampaign/errors/get_saved_segment_summaries_error.py` |
| `SegmentSummaryRootDo` | `activecampaign/models/segment_summary_root_do.py` |

### client.saved_segment_summaries.get_saved_segment_summaries_by_id

- **Route**: `GET /audiences/{segmentId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_saved_segment_summaries_by_id(segment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`
- **Params**: `segment_id` — path `segmentId`
- **Returns (parsed)**: `SegmentSummaryRootDoWithData`
- **Returns (raw)**: `ApiResult[SegmentSummaryRootDoWithData, GetSavedSegmentSummariesByIdErrorBody]`
- **Error**: `GetSavedSegmentSummariesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `SegmentSummaryRootDo` [400] · `RawError` [401, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `SegmentSummaryRootDoWithData` | `activecampaign/models/segment_summary_root_do_with_data.py` |
| `GetSavedSegmentSummariesByIdErrorBody` | `activecampaign/errors/get_saved_segment_summaries_by_id_error.py` |
| `SegmentSummaryRootDo` | `activecampaign/models/segment_summary_root_do.py` |


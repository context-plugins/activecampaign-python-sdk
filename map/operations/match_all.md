<!-- Generated file — do not edit; regenerated with the SDK. -->

# MatchAll — operations

Accessor: `client.match_all` · Source: `activecampaign/apis/match_all.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.match_all.create_match_all_request

- **Route**: `POST /api/3/segmentMatchAll`
- **Server**: `default_segments_count_history_api`
- **Signature**: `def create_match_all_request(body: RootDo | RootDoDict, *, sort: SortOrStr | None = Sort.ID, page: int | None = 1, page_size: int | None = 20, instant: InstantOrStr | None = Instant.MEMBER, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `sort` — query · `page` — query · `page_size` — query · `instant` — query · `body` — JSON body
- **Returns (parsed)**: `MatchAllResponseRootDo`
- **Returns (raw)**: `ApiResult[MatchAllResponseRootDo, CreateMatchAllRequestErrorBody]`
- **Error**: `CreateMatchAllRequestErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponseRootDo` [400] · `RawError` [401, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `RootDo` | `activecampaign/models/root_do.py` |
| `RootDoDict` | `activecampaign/models/root_do.py` |
| `SortOrStr` | `activecampaign/models/enums/sort.py` |
| `InstantOrStr` | `activecampaign/models/enums/instant.py` |
| `MatchAllResponseRootDo` | `activecampaign/models/match_all_response_root_do.py` |
| `CreateMatchAllRequestErrorBody` | `activecampaign/errors/create_match_all_request_error.py` |
| `ErrorResponseRootDo` | `activecampaign/models/error_response_root_do.py` |

### client.match_all.create_match_all_request_with_segment_id

- **Route**: `GET /api/3/segmentMatchAll/{segmentId}`
- **Server**: `default_segments_count_history_api`
- **Signature**: `def create_match_all_request_with_segment_id(segment_id: str, *, sort: SortOrStr | None = Sort.ID, page: int | None = 1, page_size: int | None = 20, instant: InstantOrStr | None = Instant.MEMBER, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`
- **Params**: `segment_id` — path `segmentId` · `sort` — query · `page` — query · `page_size` — query · `instant` — query
- **Returns (parsed)**: `MatchAllResponseRootDo`
- **Returns (raw)**: `ApiResult[MatchAllResponseRootDo, CreateMatchAllRequestWithSegmentIdErrorBody]`
- **Error**: `CreateMatchAllRequestWithSegmentIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponseRootDo` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `SortOrStr` | `activecampaign/models/enums/sort.py` |
| `InstantOrStr` | `activecampaign/models/enums/instant.py` |
| `MatchAllResponseRootDo` | `activecampaign/models/match_all_response_root_do.py` |
| `CreateMatchAllRequestWithSegmentIdErrorBody` | `activecampaign/errors/create_match_all_request_with_segment_id_error.py` |
| `ErrorResponseRootDo` | `activecampaign/models/error_response_root_do.py` |

### client.match_all.find_contact_id_by_ac_playload

- **Route**: `POST /api/3/segmentMatchSome/{segmentId}`
- **Server**: `default_segments_count_history_api`
- **Signature**: `def find_contact_id_by_ac_playload(segment_id: str, body: AdditionalCriteriaRootDo | AdditionalCriteriaRootDoDict, *, sort: SortOrStr | None = Sort.ID, page: int | None = 1, page_size: int | None = 20, instant: InstantOrStr | None = Instant.MEMBER, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`, `body`
- **Params**: `segment_id` — path `segmentId` · `sort` — query · `page` — query · `page_size` — query · `instant` — query · `body` — JSON body
- **Returns (parsed)**: `MatchAllResponseRootDo`
- **Returns (raw)**: `ApiResult[MatchAllResponseRootDo, FindContactIdByAcPlayloadErrorBody]`
- **Error**: `FindContactIdByAcPlayloadErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponseRootDo` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `AdditionalCriteriaRootDo` | `activecampaign/models/additional_criteria_root_do.py` |
| `AdditionalCriteriaRootDoDict` | `activecampaign/models/additional_criteria_root_do.py` |
| `SortOrStr` | `activecampaign/models/enums/sort.py` |
| `InstantOrStr` | `activecampaign/models/enums/instant.py` |
| `MatchAllResponseRootDo` | `activecampaign/models/match_all_response_root_do.py` |
| `FindContactIdByAcPlayloadErrorBody` | `activecampaign/errors/find_contact_id_by_ac_playload_error.py` |
| `ErrorResponseRootDo` | `activecampaign/models/error_response_root_do.py` |

### client.match_all.get_result_set_by_id

- **Route**: `GET /api/3/segmentMatchAll/{segmentId}/{runId}`
- **Server**: `default_segments_count_history_api`
- **Signature**: `def get_result_set_by_id(segment_id: str, run_id: str, *, sort: SortOrStr | None = Sort.ID, page: int | None = 1, page_size: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`, `run_id`
- **Params**: `segment_id` — path `segmentId` · `run_id` — path `runId` · `sort` — query · `page` — query · `page_size` — query
- **Returns (parsed)**: `MatchAllResponseRootDo`
- **Returns (raw)**: `ApiResult[MatchAllResponseRootDo, GetResultSetByIdErrorBody]`
- **Error**: `GetResultSetByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponseRootDo` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `SortOrStr` | `activecampaign/models/enums/sort.py` |
| `MatchAllResponseRootDo` | `activecampaign/models/match_all_response_root_do.py` |
| `GetResultSetByIdErrorBody` | `activecampaign/errors/get_result_set_by_id_error.py` |
| `ErrorResponseRootDo` | `activecampaign/models/error_response_root_do.py` |

### client.match_all.get_result_set_by_run_id

- **Route**: `GET /api/3/segmentMatchSome/{segmentId}/{runId}`
- **Server**: `default_segments_count_history_api`
- **Signature**: `def get_result_set_by_run_id(segment_id: str, run_id: str, *, page: int | None = 1, page_size: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`, `run_id`
- **Params**: `segment_id` — path `segmentId` · `run_id` — path `runId` · `page` — query · `page_size` — query
- **Returns (parsed)**: `MatchAllResponseRootDo`
- **Returns (raw)**: `ApiResult[MatchAllResponseRootDo, GetResultSetByRunIdErrorBody]`
- **Error**: `GetResultSetByRunIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponseRootDo` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `MatchAllResponseRootDo` | `activecampaign/models/match_all_response_root_do.py` |
| `GetResultSetByRunIdErrorBody` | `activecampaign/errors/get_result_set_by_run_id_error.py` |
| `ErrorResponseRootDo` | `activecampaign/models/error_response_root_do.py` |


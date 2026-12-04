<!-- Generated file — do not edit; regenerated with the SDK. -->

# MatchOne — operations

Accessor: `client.match_one` · Source: `activecampaign/apis/match_one.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.match_one.create_match_one_request

- **Route**: `GET /segmentMatch/{segmentId}/{contactId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def create_match_one_request(segment_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`, `contact_id`
- **Params**: `segment_id` — path `segmentId` · `contact_id` — path `contactId`
- **Returns (parsed)**: `MatchResponseRootDo`
- **Returns (raw)**: `ApiResult[MatchResponseRootDo, CreateMatchOneRequestErrorBody]`
- **Error**: `CreateMatchOneRequestErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse400RootDo` [400] · `ErrorResponse404RootDo` [404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `MatchResponseRootDo` | `activecampaign/models/match_response_root_do.py` |
| `CreateMatchOneRequestErrorBody` | `activecampaign/errors/create_match_one_request_error.py` |
| `ErrorResponse400RootDo` | `activecampaign/models/error_response400_root_do.py` |
| `ErrorResponse404RootDo` | `activecampaign/models/error_response404_root_do.py` |

### client.match_one.segment_match_check_by_external_id

- **Route**: `GET /segmentMatch/{segmentId}/{contactId}/{externalId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def segment_match_check_by_external_id(segment_id: str, contact_id: float, external_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `segment_id`, `contact_id`, `external_id`
- **Params**: `segment_id` — path `segmentId` · `contact_id` — path `contactId` · `external_id` — path `externalId`
- **Returns (parsed)**: `MatchResponseRootDo`
- **Returns (raw)**: `ApiResult[MatchResponseRootDo, SegmentMatchCheckByExternalIdErrorBody]`
- **Error**: `SegmentMatchCheckByExternalIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponseRootDoSegmentsMatchOneApi` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `MatchResponseRootDo` | `activecampaign/models/match_response_root_do.py` |
| `SegmentMatchCheckByExternalIdErrorBody` | `activecampaign/errors/segment_match_check_by_external_id_error.py` |
| `ErrorResponseRootDoSegmentsMatchOneApi` | `activecampaign/models/error_response_root_do_segments_match_one_api.py` |


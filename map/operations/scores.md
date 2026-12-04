<!-- Generated file — do not edit; regenerated with the SDK. -->

# Scores — operations

Accessor: `client.scores` · Source: `activecampaign/apis/scores.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.scores.list_all_scores

- **Route**: `GET /scores`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_scores(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ScoresResponseListAllScores`
- **Returns (raw)**: `ApiResult[ScoresResponseListAllScores, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ScoresResponseListAllScores` | `activecampaign/models/scores_response_list_all_scores.py` |

### client.scores.retrieve_a_score

- **Route**: `GET /scores/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_score(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ScoresResponse`
- **Returns (raw)**: `ApiResult[ScoresResponse, RetrieveAScoreErrorBody]`
- **Error**: `RetrieveAScoreErrorBody` — **Case A (typed)**
- **Error arms**: `Scores404ErrorRetrieveAScore` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScoresResponse` | `activecampaign/models/scores_response.py` |
| `RetrieveAScoreErrorBody` | `activecampaign/errors/retrieve_a_score_error.py` |
| `Scores404ErrorRetrieveAScore` | `activecampaign/models/scores404_error_retrieve_a_score.py` |


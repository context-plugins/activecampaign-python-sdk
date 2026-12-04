<!-- Generated file — do not edit; regenerated with the SDK. -->

# InsightCards — operations

Accessor: `client.insight_cards` · Source: `activecampaign/apis/insight_cards.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.insight_cards.get_insight_cards_get_list_latest

- **Route**: `GET /api/insight-cards/v1/insights`
- **Auth**: `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_insight_cards_get_list_latest(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[InsightCardResponse]`
- **Returns (raw)**: `ApiResult[list[InsightCardResponse], GetInsightCardsGetListLatestErrorBody]`
- **Error**: `GetInsightCardsGetListLatestErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InsightCardResponse` | `activecampaign/models/insight_card_response.py` |
| `GetInsightCardsGetListLatestErrorBody` | `activecampaign/errors/get_insight_cards_get_list_latest_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.insight_cards.patch_insight_cards_update_state

- **Route**: `PATCH /api/insight-cards/v1/insights/{id}`
- **Auth**: `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def patch_insight_cards_update_state(id_: str, body: UpdateStateInsightCardRequest | UpdateStateInsightCardRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `InsightCardResponse`
- **Returns (raw)**: `ApiResult[InsightCardResponse, PatchInsightCardsUpdateStateErrorBody]`
- **Error**: `PatchInsightCardsUpdateStateErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404, 422] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateStateInsightCardRequest` | `activecampaign/models/update_state_insight_card_request.py` |
| `UpdateStateInsightCardRequestDict` | `activecampaign/models/update_state_insight_card_request.py` |
| `InsightCardResponse` | `activecampaign/models/insight_card_response.py` |
| `PatchInsightCardsUpdateStateErrorBody` | `activecampaign/errors/patch_insight_cards_update_state_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |


<!-- Generated file — do not edit; regenerated with the SDK. -->

# Locales — operations

Accessor: `client.locales` · Source: `activecampaign/apis/locales.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.locales.get_locales_get_catalogs

- **Route**: `GET /api/locales/v1/catalogs`
- **Auth**: `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_locales_get_catalogs(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `LocaleCatalogsResponse`
- **Returns (raw)**: `ApiResult[LocaleCatalogsResponse, GetLocalesGetCatalogsErrorBody]`
- **Error**: `GetLocalesGetCatalogsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404, 503] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LocaleCatalogsResponse` | `activecampaign/models/locale_catalogs_response.py` |
| `GetLocalesGetCatalogsErrorBody` | `activecampaign/errors/get_locales_get_catalogs_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |


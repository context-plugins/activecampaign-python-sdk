<!-- Generated file — do not edit; regenerated with the SDK. -->

# BrandingApi — operations

Accessor: `client.branding_api` · Source: `activecampaign/apis/branding_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.branding_api.brandings

- **Route**: `GET /brandings`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def brandings(*, api_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `api_key` — query
- **Returns (parsed)**: `BrandingsResponseBrandings`
- **Returns (raw)**: `ApiResult[BrandingsResponseBrandings, BrandingsErrorBody]`
- **Error**: `BrandingsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrandingsResponseBrandings` | `activecampaign/models/brandings_response_brandings.py` |
| `BrandingsErrorBody` | `activecampaign/errors/brandings_error.py` |

### client.branding_api.get_branding

- **Route**: `GET /brandings/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_branding(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `BrandingsResponse`
- **Returns (raw)**: `ApiResult[BrandingsResponse, GetBrandingErrorBody]`
- **Error**: `GetBrandingErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrandingsResponse` | `activecampaign/models/brandings_response.py` |
| `GetBrandingErrorBody` | `activecampaign/errors/get_branding_error.py` |

### client.branding_api.update_branding

- **Route**: `PUT /brandings/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_branding(*, id_: int = 1, body: BrandingsRequest | BrandingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `BrandingsResponse`
- **Returns (raw)**: `ApiResult[BrandingsResponse, UpdateBrandingErrorBody]`
- **Error**: `UpdateBrandingErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrandingsRequest` | `activecampaign/models/brandings_request.py` |
| `BrandingsRequestDict` | `activecampaign/models/brandings_request.py` |
| `BrandingsResponse` | `activecampaign/models/brandings_response.py` |
| `UpdateBrandingErrorBody` | `activecampaign/errors/update_branding_error.py` |


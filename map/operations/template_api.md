<!-- Generated file — do not edit; regenerated with the SDK. -->

# TemplateApi — operations

Accessor: `client.template_api` · Source: `activecampaign/apis/template_api.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.template_api.create_shareable_campaign_template_link

- **Route**: `GET /template/share`
- **Server**: `default_v2_template_api`
- **Signature**: `def create_shareable_campaign_template_link(*, api_key: str | None = None, id_: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `api_key` — query · `id_` — query `id`
- **Returns (parsed)**: `TemplateShareResponse`
- **Returns (raw)**: `ApiResult[TemplateShareResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `TemplateShareResponse` | `activecampaign/models/unions/template_share_response.py` |


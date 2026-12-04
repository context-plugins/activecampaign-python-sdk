<!-- Generated file — do not edit; regenerated with the SDK. -->

# SiteTrackingApi — operations

Accessor: `client.site_tracking_api` · Source: `activecampaign/apis/site_tracking_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.site_tracking_api.enable_disable_site_tracking

- **Route**: `PUT /siteTracking`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def enable_disable_site_tracking(*, body: SiteTrackingRequest | SiteTrackingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SiteTrackingResponse`
- **Returns (raw)**: `ApiResult[SiteTrackingResponse, EnableDisableSiteTrackingErrorBody]`
- **Error**: `EnableDisableSiteTrackingErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SiteTrackingRequest` | `activecampaign/models/site_tracking_request.py` |
| `SiteTrackingRequestDict` | `activecampaign/models/site_tracking_request.py` |
| `SiteTrackingResponse` | `activecampaign/models/site_tracking_response.py` |
| `EnableDisableSiteTrackingErrorBody` | `activecampaign/errors/enable_disable_site_tracking_error.py` |

### client.site_tracking_api.retrieve_site_tracking_code

- **Route**: `GET /siteTracking/code`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_site_tracking_code(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RetrieveSiteTrackingCodeErrorBody]`
- **Error**: `RetrieveSiteTrackingCodeErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RetrieveSiteTrackingCodeErrorBody` | `activecampaign/errors/retrieve_site_tracking_code_error.py` |

### client.site_tracking_api.retrieve_site_tracking_status

- **Route**: `GET /siteTracking`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_site_tracking_status(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `SiteTrackingResponse`
- **Returns (raw)**: `ApiResult[SiteTrackingResponse, RetrieveSiteTrackingStatusErrorBody]`
- **Error**: `RetrieveSiteTrackingStatusErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SiteTrackingResponse` | `activecampaign/models/site_tracking_response.py` |
| `RetrieveSiteTrackingStatusErrorBody` | `activecampaign/errors/retrieve_site_tracking_status_error.py` |


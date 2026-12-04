<!-- Generated file — do not edit; regenerated with the SDK. -->

# Campaigns — operations

Accessor: `client.campaigns` · Source: `activecampaign/apis/campaigns.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.campaigns.create_campaign

- **Route**: `POST /campaign`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_campaign(*, body: CampaignRequest | CampaignRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CampaignResponse`
- **Returns (raw)**: `ApiResult[CampaignResponse, CreateCampaignErrorBody]`
- **Error**: `CreateCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `Campaign400ErrorCreateCampaign` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignRequest` | `activecampaign/models/campaign_request.py` |
| `CampaignRequestDict` | `activecampaign/models/campaign_request.py` |
| `CampaignResponse` | `activecampaign/models/campaign_response.py` |
| `CreateCampaignErrorBody` | `activecampaign/errors/create_campaign_error.py` |
| `Campaign400ErrorCreateCampaign` | `activecampaign/models/campaign400_error_create_campaign.py` |

### client.campaigns.duplicate_campaign

- **Route**: `POST /campaigns/{id}/copy`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def duplicate_campaign(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `CampaignsCopyResponse`
- **Returns (raw)**: `ApiResult[CampaignsCopyResponse, DuplicateCampaignErrorBody]`
- **Error**: `DuplicateCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignsCopyResponse` | `activecampaign/models/campaigns_copy_response.py` |
| `DuplicateCampaignErrorBody` | `activecampaign/errors/duplicate_campaign_error.py` |

### client.campaigns.edit_campaign

- **Route**: `PUT /campaigns/{id}/edit`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def edit_campaign(id_: int, *, body: CampaignsEditRequest | CampaignsEditRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CampaignsEditRequest` | `activecampaign/models/campaigns_edit_request.py` |
| `CampaignsEditRequestDict` | `activecampaign/models/campaigns_edit_request.py` |

### client.campaigns.list_all_campaigns

- **Route**: `GET /campaigns`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_campaigns(*, orders_sdate: str | None = "ASC", orders_ldate: str | None = None, filters_seriesid: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `orders_sdate` — query `orders[sdate]` · `orders_ldate` — query `orders[ldate]` · `filters_seriesid` — query `filters[seriesid]`
- **Returns (parsed)**: `CampaignsResponse`
- **Returns (raw)**: `ApiResult[CampaignsResponse, ListAllCampaignsErrorBody]`
- **Error**: `ListAllCampaignsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignsResponse` | `activecampaign/models/campaigns_response.py` |
| `ListAllCampaignsErrorBody` | `activecampaign/errors/list_all_campaigns_error.py` |

### client.campaigns.retrieve_a_campaign

- **Route**: `GET /campaigns/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_campaign(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `CampaignsResponseRetrieveACampaign`
- **Returns (raw)**: `ApiResult[CampaignsResponseRetrieveACampaign, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CampaignsResponseRetrieveACampaign` | `activecampaign/models/campaigns_response_retrieve_a_campaign.py` |

### client.campaigns.retrieve_links_associated_campaign

- **Route**: `GET /campaigns/{id}/links`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_links_associated_campaign(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `CampaignsLinksResponse`
- **Returns (raw)**: `ApiResult[CampaignsLinksResponse, RetrieveLinksAssociatedCampaignErrorBody]`
- **Error**: `RetrieveLinksAssociatedCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignsLinksResponse` | `activecampaign/models/campaigns_links_response.py` |
| `RetrieveLinksAssociatedCampaignErrorBody` | `activecampaign/errors/retrieve_links_associated_campaign_error.py` |


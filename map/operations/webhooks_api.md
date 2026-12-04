<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksApi — operations

Accessor: `client.webhooks_api` · Source: `activecampaign/apis/webhooks_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.webhooks_api.create_webhook

- **Route**: `POST /webhooks`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_webhook(*, body: WebhooksRequest | WebhooksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `WebhooksResponse`
- **Returns (raw)**: `ApiResult[WebhooksResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `WebhooksRequest` | `activecampaign/models/webhooks_request.py` |
| `WebhooksRequestDict` | `activecampaign/models/webhooks_request.py` |
| `WebhooksResponse` | `activecampaign/models/webhooks_response.py` |

### client.webhooks_api.delete_webhook

- **Route**: `DELETE /webhooks/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_webhook(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.webhooks_api.get_a_list_of_webhook_events

- **Route**: `GET /webhook/events`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_a_list_of_webhook_events(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `WebhookEventsResponse`
- **Returns (raw)**: `ApiResult[WebhookEventsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `WebhookEventsResponse` | `activecampaign/models/webhook_events_response.py` |

### client.webhooks_api.get_a_list_of_webhooks

- **Route**: `GET /webhooks`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_a_list_of_webhooks(*, filters_name: str | None = None, filters_url: str | None = None, filters_listid: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_name` — query `filters[name]` · `filters_url` — query `filters[url]` · `filters_listid` — query `filters[listid]`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, GetAListOfWebhooksErrorBody]`
- **Error**: `GetAListOfWebhooksErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAListOfWebhooksErrorBody` | `activecampaign/errors/get_a_list_of_webhooks_error.py` |

### client.webhooks_api.get_webhook

- **Route**: `GET /webhooks/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_webhook(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `WebhooksResponse`
- **Returns (raw)**: `ApiResult[WebhooksResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `WebhooksResponse` | `activecampaign/models/webhooks_response.py` |

### client.webhooks_api.update_webhook

- **Route**: `PUT /webhooks/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_webhook(id_: int, *, body: WebhooksRequestUpdateWebhook | WebhooksRequestUpdateWebhookDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `WebhooksResponse`
- **Returns (raw)**: `ApiResult[WebhooksResponse, UpdateWebhookErrorBody]`
- **Error**: `UpdateWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhooksRequestUpdateWebhook` | `activecampaign/models/webhooks_request_update_webhook.py` |
| `WebhooksRequestUpdateWebhookDict` | `activecampaign/models/webhooks_request_update_webhook.py` |
| `WebhooksResponse` | `activecampaign/models/webhooks_response.py` |
| `UpdateWebhookErrorBody` | `activecampaign/errors/update_webhook_error.py` |


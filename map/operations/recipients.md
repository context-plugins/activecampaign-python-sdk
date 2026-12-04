<!-- Generated file — do not edit; regenerated with the SDK. -->

# Recipients — operations

Accessor: `client.recipients` · Source: `activecampaign/apis/recipients.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recipients.export_broadcast_recipients

- **Route**: `POST /sms/broadcasts/{broadcastId}/recipients/export`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def export_broadcast_recipients(broadcast_id: int, body: SmsBroadcastsRecipientsExportRequest | SmsBroadcastsRecipientsExportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `broadcast_id`, `body`
- **Params**: `broadcast_id` — path `broadcastId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `SmsBroadcastsRecipientsExportRequest` | `activecampaign/models/sms_broadcasts_recipients_export_request.py` |
| `SmsBroadcastsRecipientsExportRequestDict` | `activecampaign/models/sms_broadcasts_recipients_export_request.py` |

### client.recipients.get_broadcast_recipients

- **Route**: `GET /sms/broadcasts/{broadcastId}/recipients`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_broadcast_recipients(broadcast_id: int, *, start_date: Date | None = None, end_date: Date | None = None, filters_deliverability: list[FiltersDeliverabilityOrStr] | None = None, filters_engagement: list[FiltersEngagementOrStr] | None = None, search: str | None = None, order_field: OrderFieldOrStr | None = None, offset: int | None = 0, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `broadcast_id`
- **Params**: `broadcast_id` — path `broadcastId` · `start_date` — query · `end_date` — query · `filters_deliverability` — query `filters[deliverability][]` · `filters_engagement` — query `filters[engagement][]` · `search` — query · `order_field` — query `order[field]` · `offset` — query · `limit` — query
- **Returns (parsed)**: `RecipientsResponse`
- **Returns (raw)**: `ApiResult[RecipientsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `FiltersDeliverabilityOrStr` | `activecampaign/models/enums/filters_deliverability.py` |
| `FiltersEngagementOrStr` | `activecampaign/models/enums/filters_engagement.py` |
| `OrderFieldOrStr` | `activecampaign/models/enums/order_field.py` |
| `RecipientsResponse` | `activecampaign/models/recipients_response.py` |


<!-- Generated file — do not edit; regenerated with the SDK. -->

# Metrics — operations

Accessor: `client.metrics` · Source: `activecampaign/apis/metrics.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metrics.export_broadcast_metrics

- **Route**: `POST /sms/broadcasts/export`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def export_broadcast_metrics(body: SmsBroadcastsExportRequest | SmsBroadcastsExportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `SmsBroadcastsExportRequest` | `activecampaign/models/sms_broadcasts_export_request.py` |
| `SmsBroadcastsExportRequestDict` | `activecampaign/models/sms_broadcasts_export_request.py` |

### client.metrics.get_broadcast_metrics

- **Route**: `POST /sms/broadcasts/metrics`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_broadcast_metrics(body: SmsBroadcastsMetricsRequest | SmsBroadcastsMetricsRequestDict, *, start_date: Date | None = None, end_date: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `start_date` — query · `end_date` — query · `body` — JSON body
- **Returns (parsed)**: `BroadcastMetricsResponse`
- **Returns (raw)**: `ApiResult[BroadcastMetricsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `SmsBroadcastsMetricsRequest` | `activecampaign/models/sms_broadcasts_metrics_request.py` |
| `SmsBroadcastsMetricsRequestDict` | `activecampaign/models/sms_broadcasts_metrics_request.py` |
| `BroadcastMetricsResponse` | `activecampaign/models/broadcast_metrics_response.py` |

### client.metrics.get_broadcast_snapshot

- **Route**: `GET /sms/broadcasts/metrics/snapshot`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_broadcast_snapshot(*, start_date: Date | None = None, end_date: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `start_date` — query · `end_date` — query
- **Returns (parsed)**: `SnapshotResponse`
- **Returns (raw)**: `ApiResult[SnapshotResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `SnapshotResponse` | `activecampaign/models/snapshot_response.py` |

### client.metrics.get_broadcast_snapshot_by_ids

- **Route**: `POST /sms/broadcasts/metrics/snapshot`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_broadcast_snapshot_by_ids(body: SmsBroadcastsMetricsSnapshotRequest | SmsBroadcastsMetricsSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SnapshotResponse`
- **Returns (raw)**: `ApiResult[SnapshotResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `SmsBroadcastsMetricsSnapshotRequest` | `activecampaign/models/sms_broadcasts_metrics_snapshot_request.py` |
| `SmsBroadcastsMetricsSnapshotRequestDict` | `activecampaign/models/sms_broadcasts_metrics_snapshot_request.py` |
| `SnapshotResponse` | `activecampaign/models/snapshot_response.py` |


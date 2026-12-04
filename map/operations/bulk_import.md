<!-- Generated file — do not edit; regenerated with the SDK. -->

# BulkImport — operations

Accessor: `client.bulk_import` · Source: `activecampaign/apis/bulk_import.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.bulk_import.bulk_import_contacts

- **Route**: `POST /import/bulk_import`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def bulk_import_contacts(*, api_token: str | None = None, body: ImportBulkImportRequest | ImportBulkImportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `api_token` — header `Api-Token` · `body` — JSON body
- **Returns (parsed)**: `ImportBulkImportResponse`
- **Returns (raw)**: `ApiResult[ImportBulkImportResponse, BulkImportContactsErrorBody]`
- **Error**: `BulkImportContactsErrorBody` — **Case A (typed)**
- **Error arms**: `ImportBulkImportResponseBulkImportContacts` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImportBulkImportRequest` | `activecampaign/models/import_bulk_import_request.py` |
| `ImportBulkImportRequestDict` | `activecampaign/models/import_bulk_import_request.py` |
| `ImportBulkImportResponse` | `activecampaign/models/import_bulk_import_response.py` |
| `BulkImportContactsErrorBody` | `activecampaign/errors/bulk_import_contacts_error.py` |
| `ImportBulkImportResponseBulkImportContacts` | `activecampaign/models/unions/import_bulk_import_response_bulk_import_contacts.py` |

### client.bulk_import.bulk_import_status_info

- **Route**: `GET /import/info`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def bulk_import_status_info(*, batch_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `batch_id` — query `batchId`
- **Returns (parsed)**: `ImportInfoResponse`
- **Returns (raw)**: `ApiResult[ImportInfoResponse, BulkImportStatusInfoErrorBody]`
- **Error**: `BulkImportStatusInfoErrorBody` — **Case A (typed)**
- **Error arms**: `ImportInfo400ErrorBulkImportStatusInfo` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImportInfoResponse` | `activecampaign/models/import_info_response.py` |
| `BulkImportStatusInfoErrorBody` | `activecampaign/errors/bulk_import_status_info_error.py` |
| `ImportInfo400ErrorBulkImportStatusInfo` | `activecampaign/models/import_info400_error_bulk_import_status_info.py` |

### client.bulk_import.bulk_import_status_list

- **Route**: `GET /import/bulk_import`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def bulk_import_status_list(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**


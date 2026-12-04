<!-- Generated file — do not edit; regenerated with the SDK. -->

# AiCustomizationDocuments — operations

Accessor: `client.ai_customization_documents` · Source: `activecampaign/apis/ai_customization_documents.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ai_customization_documents.delete_ai_customizations_documents_delete

- **Route**: `DELETE /api/ai-customizations/v1/profiles/{profile_id}/documents/{document_id}`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def delete_ai_customizations_documents_delete(profile_id: int, document_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`, `document_id`
- **Params**: `profile_id` — path · `document_id` — path
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAiCustomizationsDocumentsDeleteErrorBody]`
- **Error**: `DeleteAiCustomizationsDocumentsDeleteErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400] · `Any` [401] · `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAiCustomizationsDocumentsDeleteErrorBody` | `activecampaign/errors/delete_ai_customizations_documents_delete_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_documents.get_ai_customizations_documents_download

- **Route**: `GET /api/ai-customizations/v1/profiles/{profile_id}/documents/{document_id}/download`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_ai_customizations_documents_download(profile_id: int, document_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`, `document_id`
- **Params**: `profile_id` — path · `document_id` — path
- **Returns (parsed)**: `DocumentDownloadUrlResponse`
- **Returns (raw)**: `ApiResult[DocumentDownloadUrlResponse, GetAiCustomizationsDocumentsDownloadErrorBody]`
- **Error**: `GetAiCustomizationsDocumentsDownloadErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400] · `Any` [401] · `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `DocumentDownloadUrlResponse` | `activecampaign/models/document_download_url_response.py` |
| `GetAiCustomizationsDocumentsDownloadErrorBody` | `activecampaign/errors/get_ai_customizations_documents_download_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_documents.get_ai_customizations_documents_get

- **Route**: `GET /api/ai-customizations/v1/profiles/{profile_id}/documents/{document_id}`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_ai_customizations_documents_get(profile_id: int, document_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`, `document_id`
- **Params**: `profile_id` — path · `document_id` — path
- **Returns (parsed)**: `ProfileDocumentResponse`
- **Returns (raw)**: `ApiResult[ProfileDocumentResponse, GetAiCustomizationsDocumentsGetErrorBody]`
- **Error**: `GetAiCustomizationsDocumentsGetErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400] · `Any` [401] · `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileDocumentResponse` | `activecampaign/models/profile_document_response.py` |
| `GetAiCustomizationsDocumentsGetErrorBody` | `activecampaign/errors/get_ai_customizations_documents_get_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_documents.get_ai_customizations_documents_list

- **Route**: `GET /api/ai-customizations/v1/profiles/{profile_id}/documents`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_ai_customizations_documents_list(profile_id: int, *, page: int | None = 1, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`
- **Params**: `profile_id` — path · `page` — query · `limit` — query
- **Returns (parsed)**: `ProfileDocumentListResponse`
- **Returns (raw)**: `ApiResult[ProfileDocumentListResponse, GetAiCustomizationsDocumentsListErrorBody]`
- **Error**: `GetAiCustomizationsDocumentsListErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400] · `Any` [401] · `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileDocumentListResponse` | `activecampaign/models/profile_document_list_response.py` |
| `GetAiCustomizationsDocumentsListErrorBody` | `activecampaign/errors/get_ai_customizations_documents_list_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_documents.patch_ai_customizations_documents_update

- **Route**: `PATCH /api/ai-customizations/v1/profiles/{profile_id}/documents/{document_id}`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def patch_ai_customizations_documents_update(profile_id: int, document_id: int, body: UpdateDocumentRequest | UpdateDocumentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`, `document_id`, `body`
- **Params**: `profile_id` — path · `document_id` — path · `body` — JSON body
- **Returns (parsed)**: `ProfileDocumentResponse`
- **Returns (raw)**: `ApiResult[ProfileDocumentResponse, PatchAiCustomizationsDocumentsUpdateErrorBody]`
- **Error**: `PatchAiCustomizationsDocumentsUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400] · `Any` [401] · `RawError` [404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateDocumentRequest` | `activecampaign/models/update_document_request.py` |
| `UpdateDocumentRequestDict` | `activecampaign/models/update_document_request.py` |
| `ProfileDocumentResponse` | `activecampaign/models/profile_document_response.py` |
| `PatchAiCustomizationsDocumentsUpdateErrorBody` | `activecampaign/errors/patch_ai_customizations_documents_update_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_documents.post_ai_customizations_documents_upload

- **Route**: `POST /api/ai-customizations/v1/profiles/{profile_id}/documents`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def post_ai_customizations_documents_upload(profile_id: str, file: FileInput, *, description: str | None = None, tags: list[TagModelOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`, `file`
- **Params**: `profile_id` — path · `file` — multipart file · `description` — multipart field · `tags` — multipart field
- **Returns (parsed)**: `ProfileDocumentResponse`
- **Returns (raw)**: `ApiResult[ProfileDocumentResponse, PostAiCustomizationsDocumentsUploadErrorBody]`
- **Error**: `PostAiCustomizationsDocumentsUploadErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400] · `Any` [401] · `RawError` [404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `TagModelOrStr` | `activecampaign/models/enums/tag_model.py` |
| `ProfileDocumentResponse` | `activecampaign/models/profile_document_response.py` |
| `PostAiCustomizationsDocumentsUploadErrorBody` | `activecampaign/errors/post_ai_customizations_documents_upload_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |


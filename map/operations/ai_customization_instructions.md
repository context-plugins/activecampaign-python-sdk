<!-- Generated file — do not edit; regenerated with the SDK. -->

# AiCustomizationInstructions — operations

Accessor: `client.ai_customization_instructions` · Source: `activecampaign/apis/ai_customization_instructions.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ai_customization_instructions.delete_ai_customizations_instructions_delete

- **Route**: `DELETE /api/ai-customizations/v1/profiles/{profile_id}/instructions/{instruction_id}`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def delete_ai_customizations_instructions_delete(profile_id: int, instruction_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`, `instruction_id`
- **Params**: `profile_id` — path · `instruction_id` — path
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAiCustomizationsInstructionsDeleteErrorBody]`
- **Error**: `DeleteAiCustomizationsInstructionsDeleteErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAiCustomizationsInstructionsDeleteErrorBody` | `activecampaign/errors/delete_ai_customizations_instructions_delete_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_instructions.get_ai_customizations_instructions_get

- **Route**: `GET /api/ai-customizations/v1/profiles/{profile_id}/instructions/{instruction_id}`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_ai_customizations_instructions_get(profile_id: int, instruction_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`, `instruction_id`
- **Params**: `profile_id` — path · `instruction_id` — path
- **Returns (parsed)**: `CustomInstructionResponse`
- **Returns (raw)**: `ApiResult[CustomInstructionResponse, GetAiCustomizationsInstructionsGetErrorBody]`
- **Error**: `GetAiCustomizationsInstructionsGetErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomInstructionResponse` | `activecampaign/models/custom_instruction_response.py` |
| `GetAiCustomizationsInstructionsGetErrorBody` | `activecampaign/errors/get_ai_customizations_instructions_get_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_instructions.get_ai_customizations_instructions_list

- **Route**: `GET /api/ai-customizations/v1/profiles/{profile_id}/instructions`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_ai_customizations_instructions_list(profile_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`
- **Params**: `profile_id` — path
- **Returns (parsed)**: `CustomInstructionListResponse`
- **Returns (raw)**: `ApiResult[CustomInstructionListResponse, GetAiCustomizationsInstructionsListErrorBody]`
- **Error**: `GetAiCustomizationsInstructionsListErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomInstructionListResponse` | `activecampaign/models/custom_instruction_list_response.py` |
| `GetAiCustomizationsInstructionsListErrorBody` | `activecampaign/errors/get_ai_customizations_instructions_list_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_instructions.patch_ai_customizations_instructions_update

- **Route**: `PATCH /api/ai-customizations/v1/profiles/{profile_id}/instructions/{instruction_id}`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def patch_ai_customizations_instructions_update(profile_id: int, instruction_id: int, body: UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOf | UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOfDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`, `instruction_id`, `body`
- **Params**: `profile_id` — path · `instruction_id` — path · `body` — JSON body
- **Returns (parsed)**: `CustomInstructionResponse`
- **Returns (raw)**: `ApiResult[CustomInstructionResponse, PatchAiCustomizationsInstructionsUpdateErrorBody]`
- **Error**: `PatchAiCustomizationsInstructionsUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404, 422] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOf` | `activecampaign/models/unions/update_custom_instruction_request_patch_ai_customizations_instructions_update_one_of.py` |
| `UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOfDict` | `activecampaign/models/unions/update_custom_instruction_request_patch_ai_customizations_instructions_update_one_of.py` |
| `CustomInstructionResponse` | `activecampaign/models/custom_instruction_response.py` |
| `PatchAiCustomizationsInstructionsUpdateErrorBody` | `activecampaign/errors/patch_ai_customizations_instructions_update_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_instructions.post_ai_customizations_instructions_create

- **Route**: `POST /api/ai-customizations/v1/profiles/{profile_id}/instructions`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def post_ai_customizations_instructions_create(profile_id: int, body: CreateCustomInstructionRequest | CreateCustomInstructionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`, `body`
- **Params**: `profile_id` — path · `body` — JSON body
- **Returns (parsed)**: `CreateCustomInstructionResponse`
- **Returns (raw)**: `ApiResult[CreateCustomInstructionResponse, PostAiCustomizationsInstructionsCreateErrorBody]`
- **Error**: `PostAiCustomizationsInstructionsCreateErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404, 422] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateCustomInstructionRequest` | `activecampaign/models/create_custom_instruction_request.py` |
| `CreateCustomInstructionRequestDict` | `activecampaign/models/create_custom_instruction_request.py` |
| `CreateCustomInstructionResponse` | `activecampaign/models/create_custom_instruction_response.py` |
| `PostAiCustomizationsInstructionsCreateErrorBody` | `activecampaign/errors/post_ai_customizations_instructions_create_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |


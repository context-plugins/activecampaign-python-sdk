<!-- Generated file — do not edit; regenerated with the SDK. -->

# AiCustomizationProfiles — operations

Accessor: `client.ai_customization_profiles` · Source: `activecampaign/apis/ai_customization_profiles.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ai_customization_profiles.delete_ai_customizations_profiles_delete

- **Route**: `DELETE /api/ai-customizations/v1/profiles/{id}`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def delete_ai_customizations_profiles_delete(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAiCustomizationsProfilesDeleteErrorBody]`
- **Error**: `DeleteAiCustomizationsProfilesDeleteErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAiCustomizationsProfilesDeleteErrorBody` | `activecampaign/errors/delete_ai_customizations_profiles_delete_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_profiles.get_ai_customizations_profiles_get

- **Route**: `GET /api/ai-customizations/v1/profiles/{id}`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_ai_customizations_profiles_get(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ProfileResponse`
- **Returns (raw)**: `ApiResult[ProfileResponse, GetAiCustomizationsProfilesGetErrorBody]`
- **Error**: `GetAiCustomizationsProfilesGetErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileResponse` | `activecampaign/models/profile_response.py` |
| `GetAiCustomizationsProfilesGetErrorBody` | `activecampaign/errors/get_ai_customizations_profiles_get_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_profiles.get_ai_customizations_profiles_get_by_child_account

- **Route**: `GET /api/ai-customizations/v1/profiles/child-accounts/{childAccountId}`
- **Auth**: `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_ai_customizations_profiles_get_by_child_account(child_account_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `child_account_id`
- **Params**: `child_account_id` — path `childAccountId`
- **Returns (parsed)**: `ApiAiCustomizationsV1ProfilesChildAccountsResponse`
- **Returns (raw)**: `ApiResult[ApiAiCustomizationsV1ProfilesChildAccountsResponse, GetAiCustomizationsProfilesGetByChildAccountErrorBody]`
- **Error**: `GetAiCustomizationsProfilesGetByChildAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiAiCustomizationsV1ProfilesChildAccountsResponse` | `activecampaign/models/api_ai_customizations_v1_profiles_child_accounts_response.py` |
| `GetAiCustomizationsProfilesGetByChildAccountErrorBody` | `activecampaign/errors/get_ai_customizations_profiles_get_by_child_account_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_profiles.get_ai_customizations_profiles_list

- **Route**: `GET /api/ai-customizations/v1/profiles`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def get_ai_customizations_profiles_list(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ProfileListResponse`
- **Returns (raw)**: `ApiResult[ProfileListResponse, GetAiCustomizationsProfilesListErrorBody]`
- **Error**: `GetAiCustomizationsProfilesListErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileListResponse` | `activecampaign/models/profile_list_response.py` |
| `GetAiCustomizationsProfilesListErrorBody` | `activecampaign/errors/get_ai_customizations_profiles_list_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_profiles.patch_ai_customizations_profiles_assign_accounts

- **Route**: `PATCH /api/ai-customizations/v1/profiles/{id}/accounts`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def patch_ai_customizations_profiles_assign_accounts(id_: int, body: AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOf | AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOfDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PatchAiCustomizationsProfilesAssignAccountsErrorBody]`
- **Error**: `PatchAiCustomizationsProfilesAssignAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 403, 404, 422] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOf` | `activecampaign/models/unions/assign_accounts_to_profile_request_patch_ai_customizations_profiles_assign_accounts_one_of.py` |
| `AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOfDict` | `activecampaign/models/unions/assign_accounts_to_profile_request_patch_ai_customizations_profiles_assign_accounts_one_of.py` |
| `PatchAiCustomizationsProfilesAssignAccountsErrorBody` | `activecampaign/errors/patch_ai_customizations_profiles_assign_accounts_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_profiles.patch_ai_customizations_profiles_update

- **Route**: `PATCH /api/ai-customizations/v1/profiles/{id}`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def patch_ai_customizations_profiles_update(id_: int, body: UpdateProfileRequest | UpdateProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ProfileResponse`
- **Returns (raw)**: `ApiResult[ProfileResponse, PatchAiCustomizationsProfilesUpdateErrorBody]`
- **Error**: `PatchAiCustomizationsProfilesUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404, 409, 422] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateProfileRequest` | `activecampaign/models/update_profile_request.py` |
| `UpdateProfileRequestDict` | `activecampaign/models/update_profile_request.py` |
| `ProfileResponse` | `activecampaign/models/profile_response.py` |
| `PatchAiCustomizationsProfilesUpdateErrorBody` | `activecampaign/errors/patch_ai_customizations_profiles_update_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |

### client.ai_customization_profiles.post_ai_customizations_profiles_create

- **Route**: `POST /api/ai-customizations/v1/profiles`
- **Auth**: `partner_api_key` OR `partner_jwt_bearer_auth`
- **Server**: `default_partners_ai_customization_documents_api`
- **Signature**: `def post_ai_customizations_profiles_create(body: CreateProfileRequest | CreateProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateProfileResponse`
- **Returns (raw)**: `ApiResult[CreateProfileResponse, PostAiCustomizationsProfilesCreateErrorBody]`
- **Error**: `PostAiCustomizationsProfilesCreateErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorResponse` [400, 404, 409, 422] · `Any` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateProfileRequest` | `activecampaign/models/create_profile_request.py` |
| `CreateProfileRequestDict` | `activecampaign/models/create_profile_request.py` |
| `CreateProfileResponse` | `activecampaign/models/create_profile_response.py` |
| `PostAiCustomizationsProfilesCreateErrorBody` | `activecampaign/errors/post_ai_customizations_profiles_create_error.py` |
| `ApiErrorResponse` | `activecampaign/models/api_error_response.py` |


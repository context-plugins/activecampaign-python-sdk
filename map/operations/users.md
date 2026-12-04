<!-- Generated file — do not edit; regenerated with the SDK. -->

# Users — operations

Accessor: `client.users` · Source: `activecampaign/apis/users.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.users.create_user

- **Route**: `POST /users`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_user(*, body: UsersRequest | UsersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UsersResponse`
- **Returns (raw)**: `ApiResult[UsersResponse, CreateUserErrorBody]`
- **Error**: `CreateUserErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersRequest` | `activecampaign/models/users_request.py` |
| `UsersRequestDict` | `activecampaign/models/users_request.py` |
| `UsersResponse` | `activecampaign/models/users_response.py` |
| `CreateUserErrorBody` | `activecampaign/errors/create_user_error.py` |

### client.users.delete_user

- **Route**: `DELETE /users/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_user(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteUserErrorBody]`
- **Error**: `DeleteUserErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteUserErrorBody` | `activecampaign/errors/delete_user_error.py` |

### client.users.get_user

- **Route**: `GET /users/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_user(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `UsersResponseGetUser`
- **Returns (raw)**: `ApiResult[UsersResponseGetUser, GetUserErrorBody]`
- **Error**: `GetUserErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersResponseGetUser` | `activecampaign/models/users_response_get_user.py` |
| `GetUserErrorBody` | `activecampaign/errors/get_user_error.py` |

### client.users.get_user_email

- **Route**: `GET /users/email/{email}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_user_email(email: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `email`
- **Params**: `email` — path
- **Returns (parsed)**: `UsersEmailResponse`
- **Returns (raw)**: `ApiResult[UsersEmailResponse, GetUserEmailErrorBody]`
- **Error**: `GetUserEmailErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersEmailResponse` | `activecampaign/models/users_email_response.py` |
| `GetUserEmailErrorBody` | `activecampaign/errors/get_user_email_error.py` |

### client.users.get_user_loggedin

- **Route**: `GET /users/me`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_user_loggedin(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `UsersMeResponse`
- **Returns (raw)**: `ApiResult[UsersMeResponse, GetUserLoggedinErrorBody]`
- **Error**: `GetUserLoggedinErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersMeResponse` | `activecampaign/models/users_me_response.py` |
| `GetUserLoggedinErrorBody` | `activecampaign/errors/get_user_loggedin_error.py` |

### client.users.get_user_username

- **Route**: `GET /users/username/{username}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_user_username(username: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `username`
- **Params**: `username` — path
- **Returns (parsed)**: `UsersUsernameResponse`
- **Returns (raw)**: `ApiResult[UsersUsernameResponse, GetUserUsernameErrorBody]`
- **Error**: `GetUserUsernameErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersUsernameResponse` | `activecampaign/models/users_username_response.py` |
| `GetUserUsernameErrorBody` | `activecampaign/errors/get_user_username_error.py` |

### client.users.list_all_users

- **Route**: `GET /users`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_users(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `UsersResponseListAllUsers`
- **Returns (raw)**: `ApiResult[UsersResponseListAllUsers, ListAllUsersErrorBody]`
- **Error**: `ListAllUsersErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersResponseListAllUsers` | `activecampaign/models/users_response_list_all_users.py` |
| `ListAllUsersErrorBody` | `activecampaign/errors/list_all_users_error.py` |

### client.users.update_user

- **Route**: `PUT /users/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_user(id_: int, *, body: UsersRequestUpdateUser | UsersRequestUpdateUserDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `UsersResponseUpdateUser`
- **Returns (raw)**: `ApiResult[UsersResponseUpdateUser, UpdateUserErrorBody]`
- **Error**: `UpdateUserErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersRequestUpdateUser` | `activecampaign/models/users_request_update_user.py` |
| `UsersRequestUpdateUserDict` | `activecampaign/models/users_request_update_user.py` |
| `UsersResponseUpdateUser` | `activecampaign/models/users_response_update_user.py` |
| `UpdateUserErrorBody` | `activecampaign/errors/update_user_error.py` |


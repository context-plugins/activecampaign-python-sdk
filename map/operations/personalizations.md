<!-- Generated file — do not edit; regenerated with the SDK. -->

# Personalizations — operations

Accessor: `client.personalizations` · Source: `activecampaign/apis/personalizations.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.personalizations.bulk_delete_variables

- **Route**: `DELETE /personalizations/bulkdelete`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def bulk_delete_variables(*, ids: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `ids` — query
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.personalizations.create_variable

- **Route**: `POST /personalizations`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_variable(*, body: PersonalizationsRequest | PersonalizationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PersonalizationsResponseCreateVariable`
- **Returns (raw)**: `ApiResult[PersonalizationsResponseCreateVariable, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PersonalizationsRequest` | `activecampaign/models/personalizations_request.py` |
| `PersonalizationsRequestDict` | `activecampaign/models/personalizations_request.py` |
| `PersonalizationsResponseCreateVariable` | `activecampaign/models/personalizations_response_create_variable.py` |

### client.personalizations.delete_variable

- **Route**: `DELETE /personalizations/{variableID}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_variable(variable_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `variable_id`
- **Params**: `variable_id` — path `variableID`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteVariableErrorBody]`
- **Error**: `DeleteVariableErrorBody` — **Case A (typed)**
- **Error arms**: `Personalizations400ErrorDeleteVariable` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteVariableErrorBody` | `activecampaign/errors/delete_variable_error.py` |
| `Personalizations400ErrorDeleteVariable` | `activecampaign/models/personalizations400_error_delete_variable.py` |

### client.personalizations.edit_variable

- **Route**: `PUT /personalizations/{variableID}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def edit_variable(variable_id: int, *, body: PersonalizationsRequest | PersonalizationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `variable_id`
- **Params**: `variable_id` — path `variableID` · `body` — JSON body
- **Returns (parsed)**: `PersonalizationsResponseEditVariable`
- **Returns (raw)**: `ApiResult[PersonalizationsResponseEditVariable, EditVariableErrorBody]`
- **Error**: `EditVariableErrorBody` — **Case A (typed)**
- **Error arms**: `Personalizations404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PersonalizationsRequest` | `activecampaign/models/personalizations_request.py` |
| `PersonalizationsRequestDict` | `activecampaign/models/personalizations_request.py` |
| `PersonalizationsResponseEditVariable` | `activecampaign/models/personalizations_response_edit_variable.py` |
| `EditVariableErrorBody` | `activecampaign/errors/edit_variable_error.py` |
| `Personalizations404ErrorModel` | `activecampaign/models/personalizations404_error_model.py` |

### client.personalizations.get_personalization_id_lock

- **Route**: `PATCH /personalizations/{variableID}/lock`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_personalization_id_lock(variable_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `variable_id`
- **Params**: `variable_id` — path `variableID`
- **Returns (parsed)**: `PersonalizationsLockResponse`
- **Returns (raw)**: `ApiResult[PersonalizationsLockResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PersonalizationsLockResponse` | `activecampaign/models/personalizations_lock_response.py` |

### client.personalizations.list_variables

- **Route**: `GET /personalizations`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_variables(*, orders_format: str | None = None, orders_tag: str | None = None, orders_name: str | None = None, orders_content: str | None = None, filter_name: str | None = None, filter_tag: str | None = None, filter_list_name: str | None = None, filter_content: str | None = None, filter_format: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `orders_format` — query `orders[format]` · `orders_tag` — query `orders[tag]` · `orders_name` — query `orders[name]` · `orders_content` — query `orders[content]` · `filter_name` — query `filter[name]` · `filter_tag` — query `filter[tag]` · `filter_list_name` — query `filter[listName]` · `filter_content` — query `filter[content]` · `filter_format` — query `filter[format]` · `limit` — query
- **Returns (parsed)**: `PersonalizationsResponse`
- **Returns (raw)**: `ApiResult[PersonalizationsResponse, ListVariablesErrorBody]`
- **Error**: `ListVariablesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PersonalizationsResponse` | `activecampaign/models/personalizations_response.py` |
| `ListVariablesErrorBody` | `activecampaign/errors/list_variables_error.py` |

### client.personalizations.patch_new_endpoint

- **Route**: `PATCH /personalizations/{variableID}/unlock`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def patch_new_endpoint(variable_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `variable_id`
- **Params**: `variable_id` — path `variableID`
- **Returns (parsed)**: `PersonalizationsUnlockResponse`
- **Returns (raw)**: `ApiResult[PersonalizationsUnlockResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PersonalizationsUnlockResponse` | `activecampaign/models/personalizations_unlock_response.py` |

### client.personalizations.retrieve_variable

- **Route**: `GET /personalizations/{variableID}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_variable(variable_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `variable_id`
- **Params**: `variable_id` — path `variableID`
- **Returns (parsed)**: `PersonalizationsResponseRetrieveVariable`
- **Returns (raw)**: `ApiResult[PersonalizationsResponseRetrieveVariable, RetrieveVariableErrorBody]`
- **Error**: `RetrieveVariableErrorBody` — **Case A (typed)**
- **Error arms**: `Personalizations404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PersonalizationsResponseRetrieveVariable` | `activecampaign/models/personalizations_response_retrieve_variable.py` |
| `RetrieveVariableErrorBody` | `activecampaign/errors/retrieve_variable_error.py` |
| `Personalizations404ErrorModel` | `activecampaign/models/personalizations404_error_model.py` |


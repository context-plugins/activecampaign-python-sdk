<!-- Generated file — do not edit; regenerated with the SDK. -->

# Lists — operations

Accessor: `client.lists` · Source: `activecampaign/apis/lists.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lists.create_a_list_group_permission

- **Route**: `POST /listGroups`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_list_group_permission(*, body: ListGroupsRequest | ListGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListGroupsResponse`
- **Returns (raw)**: `ApiResult[ListGroupsResponse, CreateAListGroupPermissionErrorBody]`
- **Error**: `CreateAListGroupPermissionErrorBody` — **Case A (typed)**
- **Error arms**: `ListGroups403ErrorCreateAListGroupPermission` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListGroupsRequest` | `activecampaign/models/list_groups_request.py` |
| `ListGroupsRequestDict` | `activecampaign/models/list_groups_request.py` |
| `ListGroupsResponse` | `activecampaign/models/list_groups_response.py` |
| `CreateAListGroupPermissionErrorBody` | `activecampaign/errors/create_a_list_group_permission_error.py` |
| `ListGroups403ErrorCreateAListGroupPermission` | `activecampaign/models/list_groups403_error_create_a_list_group_permission.py` |

### client.lists.create_new_list

- **Route**: `POST /lists`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_new_list(*, body: ListsRequest | ListsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListsResponse`
- **Returns (raw)**: `ApiResult[ListsResponse, CreateNewListErrorBody]`
- **Error**: `CreateNewListErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Lists403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListsRequest` | `activecampaign/models/lists_request.py` |
| `ListsRequestDict` | `activecampaign/models/lists_request.py` |
| `ListsResponse` | `activecampaign/models/lists_response.py` |
| `CreateNewListErrorBody` | `activecampaign/errors/create_new_list_error.py` |
| `Lists403ErrorModel` | `activecampaign/models/lists403_error_model.py` |

### client.lists.delete_a_list

- **Route**: `DELETE /lists/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_list(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAListErrorBody]`
- **Error**: `DeleteAListErrorBody` — **Case A (typed)**
- **Error arms**: `Lists403ErrorDeleteAListModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAListErrorBody` | `activecampaign/errors/delete_a_list_error.py` |
| `Lists403ErrorDeleteAListModel` | `activecampaign/models/lists403_error_delete_a_list_model.py` |

### client.lists.exclusions_retrieve_a_list

- **Route**: `GET /lists/exclusions`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def exclusions_retrieve_a_list(*, filters_match_phrase: str | None = None, filters_lists: list[int] | None = None, orders_match_phrase: OrdersMatchPhraseOrStr | None = None, orders_lists: OrdersListsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_match_phrase` — query `filters[matchPhrase]` · `filters_lists` — query `filters[lists]` · `orders_match_phrase` — query `orders[matchPhrase]` · `orders_lists` — query `orders[lists]`
- **Returns (parsed)**: `ListsExclusionsResponseExclusionsRetrieveAList`
- **Returns (raw)**: `ApiResult[ListsExclusionsResponseExclusionsRetrieveAList, ExclusionsRetrieveAListErrorBody]`
- **Error**: `ExclusionsRetrieveAListErrorBody` — **Case A (typed)**
- **Error arms**: `ListsExclusions422ErrorModel` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrdersMatchPhraseOrStr` | `activecampaign/models/enums/orders_match_phrase.py` |
| `OrdersListsOrStr` | `activecampaign/models/enums/orders_lists.py` |
| `ListsExclusionsResponseExclusionsRetrieveAList` | `activecampaign/models/lists_exclusions_response_exclusions_retrieve_a_list.py` |
| `ExclusionsRetrieveAListErrorBody` | `activecampaign/errors/exclusions_retrieve_a_list_error.py` |
| `ListsExclusions422ErrorModel` | `activecampaign/models/lists_exclusions422_error_model.py` |

### client.lists.exclusions_retrieve_an_exclusion

- **Route**: `GET /lists/exclusions/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def exclusions_retrieve_an_exclusion(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ListsExclusionsResponse`
- **Returns (raw)**: `ApiResult[ListsExclusionsResponse, ExclusionsRetrieveAnExclusionErrorBody]`
- **Error**: `ExclusionsRetrieveAnExclusionErrorBody` — **Case A (typed)**
- **Error arms**: `ListsExclusions404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListsExclusionsResponse` | `activecampaign/models/lists_exclusions_response.py` |
| `ExclusionsRetrieveAnExclusionErrorBody` | `activecampaign/errors/exclusions_retrieve_an_exclusion_error.py` |
| `ListsExclusions404ErrorModel` | `activecampaign/models/lists_exclusions404_error_model.py` |

### client.lists.retrieve_a_list

- **Route**: `GET /lists/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_list(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ListsResponseRetrieveAList`
- **Returns (raw)**: `ApiResult[ListsResponseRetrieveAList, RetrieveAListErrorBody]`
- **Error**: `RetrieveAListErrorBody` — **Case A (typed)**
- **Error arms**: `Lists403ErrorModel` [403] · `Lists404ErrorRetrieveAList` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListsResponseRetrieveAList` | `activecampaign/models/lists_response_retrieve_a_list.py` |
| `RetrieveAListErrorBody` | `activecampaign/errors/retrieve_a_list_error.py` |
| `Lists403ErrorModel` | `activecampaign/models/lists403_error_model.py` |
| `Lists404ErrorRetrieveAList` | `activecampaign/models/lists404_error_retrieve_a_list.py` |

### client.lists.retrieve_all_lists

- **Route**: `GET /lists`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_all_lists(*, filters_name: str | None = None, limit: int | None = None, filters_name_operator: str | None = None, orders_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_name` — query `filters[name]` · `limit` — query · `filters_name_operator` — query `filters[name][<operator>]` · `orders_name` — query `orders[name]`
- **Returns (parsed)**: `ListsResponseRetrieveAllLists`
- **Returns (raw)**: `ApiResult[ListsResponseRetrieveAllLists, RetrieveAllListsErrorBody]`
- **Error**: `RetrieveAllListsErrorBody` — **Case A (typed)**
- **Error arms**: `Lists403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListsResponseRetrieveAllLists` | `activecampaign/models/lists_response_retrieve_all_lists.py` |
| `RetrieveAllListsErrorBody` | `activecampaign/errors/retrieve_all_lists_error.py` |
| `Lists403ErrorModel` | `activecampaign/models/lists403_error_model.py` |

### client.lists.update_an_exclusion

- **Route**: `PUT /lists/exclusions/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_an_exclusion(id_: int, *, body: ListsExclusionsRequest | ListsExclusionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ListsExclusionsResponse`
- **Returns (raw)**: `ApiResult[ListsExclusionsResponse, UpdateAnExclusionErrorBody]`
- **Error**: `UpdateAnExclusionErrorBody` — **Case A (typed)**
- **Error arms**: `ListsExclusions403ErrorUpdateAnExclusion` [403] · `ListsExclusions404ErrorModel` [404] · `ListsExclusions422ErrorModel` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListsExclusionsRequest` | `activecampaign/models/lists_exclusions_request.py` |
| `ListsExclusionsRequestDict` | `activecampaign/models/lists_exclusions_request.py` |
| `ListsExclusionsResponse` | `activecampaign/models/lists_exclusions_response.py` |
| `UpdateAnExclusionErrorBody` | `activecampaign/errors/update_an_exclusion_error.py` |
| `ListsExclusions403ErrorUpdateAnExclusion` | `activecampaign/models/lists_exclusions403_error_update_an_exclusion.py` |
| `ListsExclusions404ErrorModel` | `activecampaign/models/lists_exclusions404_error_model.py` |
| `ListsExclusions422ErrorModel` | `activecampaign/models/lists_exclusions422_error_model.py` |


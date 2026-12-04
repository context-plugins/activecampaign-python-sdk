<!-- Generated file — do not edit; regenerated with the SDK. -->

# Groups — operations

Accessor: `client.groups` · Source: `activecampaign/apis/groups.py` · 12 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.groups.add_custom_field_to_field_group

- **Route**: `POST /groupMembers`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def add_custom_field_to_field_group(*, body: GroupMembersRequest | GroupMembersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GroupMembersResponse`
- **Returns (raw)**: `ApiResult[GroupMembersResponse, AddCustomFieldToFieldGroupErrorBody]`
- **Error**: `AddCustomFieldToFieldGroupErrorBody` — **Case A (typed)**
- **Error arms**: `GroupMembers403ErrorModel` [403] · `GroupMembers404ErrorModel` [404] · `GroupMembers422ErrorModel` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupMembersRequest` | `activecampaign/models/group_members_request.py` |
| `GroupMembersRequestDict` | `activecampaign/models/group_members_request.py` |
| `GroupMembersResponse` | `activecampaign/models/group_members_response.py` |
| `AddCustomFieldToFieldGroupErrorBody` | `activecampaign/errors/add_custom_field_to_field_group_error.py` |
| `GroupMembers403ErrorModel` | `activecampaign/models/group_members403_error_model.py` |
| `GroupMembers404ErrorModel` | `activecampaign/models/group_members404_error_model.py` |
| `GroupMembers422ErrorModel` | `activecampaign/models/group_members422_error_model.py` |

### client.groups.create_a_custom_field_group

- **Route**: `POST /groupDefinitions`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_custom_field_group(*, group_definition_label: str | None = None, group_definition_ordernum: int | None = None, group_definition_group_type: int | None = None, body: GroupDefinitionsRequest | GroupDefinitionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `group_definition_label` — query `groupDefinition.label` · `group_definition_ordernum` — query `groupDefinition.ordernum` · `group_definition_group_type` — query `groupDefinition.groupType` · `body` — JSON body
- **Returns (parsed)**: `GroupDefinitionsResponse`
- **Returns (raw)**: `ApiResult[GroupDefinitionsResponse, CreateACustomFieldGroupErrorBody]`
- **Error**: `CreateACustomFieldGroupErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupDefinitionsRequest` | `activecampaign/models/group_definitions_request.py` |
| `GroupDefinitionsRequestDict` | `activecampaign/models/group_definitions_request.py` |
| `GroupDefinitionsResponse` | `activecampaign/models/group_definitions_response.py` |
| `CreateACustomFieldGroupErrorBody` | `activecampaign/errors/create_a_custom_field_group_error.py` |

### client.groups.create_a_new_group

- **Route**: `POST /groups`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_new_group(*, body: GroupsRequest | GroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GroupsResponse`
- **Returns (raw)**: `ApiResult[GroupsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `GroupsRequest` | `activecampaign/models/groups_request.py` |
| `GroupsRequestDict` | `activecampaign/models/groups_request.py` |
| `GroupsResponse` | `activecampaign/models/groups_response.py` |

### client.groups.delete_a_group_1

- **Route**: `DELETE /groups/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_group_1(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAGroup1ErrorBody]`
- **Error**: `DeleteAGroup1ErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAGroup1ErrorBody` | `activecampaign/errors/delete_a_group1_error.py` |

### client.groups.delete_custom_field_field_group

- **Route**: `DELETE /groupMembers/{groupID}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_custom_field_field_group(group_id: str, *, body: Any | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupID` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCustomFieldFieldGroupErrorBody]`
- **Error**: `DeleteCustomFieldFieldGroupErrorBody` — **Case A (typed)**
- **Error arms**: `GroupMembers404ErrorWithErrorsModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCustomFieldFieldGroupErrorBody` | `activecampaign/errors/delete_custom_field_field_group_error.py` |
| `GroupMembers404ErrorWithErrorsModel` | `activecampaign/models/group_members404_error_with_errors_model.py` |

### client.groups.get_all_custom_field_groups

- **Route**: `GET /groupMembers`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_all_custom_field_groups(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GroupMembersResponseGetAllCustomFieldGroups`
- **Returns (raw)**: `ApiResult[GroupMembersResponseGetAllCustomFieldGroups, GetAllCustomFieldGroupsErrorBody]`
- **Error**: `GetAllCustomFieldGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupMembersResponseGetAllCustomFieldGroups` | `activecampaign/models/group_members_response_get_all_custom_field_groups.py` |
| `GetAllCustomFieldGroupsErrorBody` | `activecampaign/errors/get_all_custom_field_groups_error.py` |

### client.groups.get_custom_field_to_field_group

- **Route**: `GET /groupMembers/{groupID}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_custom_field_to_field_group(group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupID`
- **Returns (parsed)**: `GroupMembersResponseGetCustomFieldToFieldGroup`
- **Returns (raw)**: `ApiResult[GroupMembersResponseGetCustomFieldToFieldGroup, GetCustomFieldToFieldGroupErrorBody]`
- **Error**: `GetCustomFieldToFieldGroupErrorBody` — **Case A (typed)**
- **Error arms**: `GroupMembers404ErrorWithErrorsModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupMembersResponseGetCustomFieldToFieldGroup` | `activecampaign/models/group_members_response_get_custom_field_to_field_group.py` |
| `GetCustomFieldToFieldGroupErrorBody` | `activecampaign/errors/get_custom_field_to_field_group_error.py` |
| `GroupMembers404ErrorWithErrorsModel` | `activecampaign/models/group_members404_error_with_errors_model.py` |

### client.groups.list_all_group_limits

- **Route**: `GET /groupLimits`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_group_limits(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GroupLimitsResponse`
- **Returns (raw)**: `ApiResult[GroupLimitsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `GroupLimitsResponse` | `activecampaign/models/group_limits_response.py` |

### client.groups.list_all_groups

- **Route**: `GET /groups`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_groups(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GroupsResponseListAllGroups`
- **Returns (raw)**: `ApiResult[GroupsResponseListAllGroups, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `GroupsResponseListAllGroups` | `activecampaign/models/groups_response_list_all_groups.py` |

### client.groups.retrieve_a_group

- **Route**: `GET /groups/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_group(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GroupsResponseRetrieveAGroup`
- **Returns (raw)**: `ApiResult[GroupsResponseRetrieveAGroup, RetrieveAGroupErrorBody]`
- **Error**: `RetrieveAGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Groups403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsResponseRetrieveAGroup` | `activecampaign/models/groups_response_retrieve_a_group.py` |
| `RetrieveAGroupErrorBody` | `activecampaign/errors/retrieve_a_group_error.py` |
| `Groups403ErrorModel` | `activecampaign/models/groups403_error_model.py` |

### client.groups.update_a_group

- **Route**: `PUT /groups/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_group(id_: int, *, body: GroupsRequestUpdateAGroup | GroupsRequestUpdateAGroupDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `GroupsResponse`
- **Returns (raw)**: `ApiResult[GroupsResponse, UpdateAGroupErrorBody]`
- **Error**: `UpdateAGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Groups403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsRequestUpdateAGroup` | `activecampaign/models/groups_request_update_a_group.py` |
| `GroupsRequestUpdateAGroupDict` | `activecampaign/models/groups_request_update_a_group.py` |
| `GroupsResponse` | `activecampaign/models/groups_response.py` |
| `UpdateAGroupErrorBody` | `activecampaign/errors/update_a_group_error.py` |
| `Groups403ErrorModel` | `activecampaign/models/groups403_error_model.py` |

### client.groups.update_custom_field_field_group

- **Route**: `PUT /groupMembers/{groupId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_custom_field_field_group(group_id: str, *, body: GroupMembersRequestUpdateCustomFieldFieldGroup | GroupMembersRequestUpdateCustomFieldFieldGroupDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId` · `body` — JSON body
- **Returns (parsed)**: `GroupMembersResponse`
- **Returns (raw)**: `ApiResult[GroupMembersResponse, UpdateCustomFieldFieldGroupErrorBody]`
- **Error**: `UpdateCustomFieldFieldGroupErrorBody` — **Case A (typed)**
- **Error arms**: `GroupMembers403ErrorModel` [403] · `GroupMembers404ErrorModel` [404] · `GroupMembers422ErrorModel` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupMembersRequestUpdateCustomFieldFieldGroup` | `activecampaign/models/group_members_request_update_custom_field_field_group.py` |
| `GroupMembersRequestUpdateCustomFieldFieldGroupDict` | `activecampaign/models/group_members_request_update_custom_field_field_group.py` |
| `GroupMembersResponse` | `activecampaign/models/group_members_response.py` |
| `UpdateCustomFieldFieldGroupErrorBody` | `activecampaign/errors/update_custom_field_field_group_error.py` |
| `GroupMembers403ErrorModel` | `activecampaign/models/group_members403_error_model.py` |
| `GroupMembers404ErrorModel` | `activecampaign/models/group_members404_error_model.py` |
| `GroupMembers422ErrorModel` | `activecampaign/models/group_members422_error_model.py` |


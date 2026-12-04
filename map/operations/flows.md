<!-- Generated file — do not edit; regenerated with the SDK. -->

# Flows — operations

Accessor: `client.flows` · Source: `activecampaign/apis/flows.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.flows.create_a_flow_execution

- **Route**: `POST /channel/whatsapp/flow/{id}/run`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def create_a_flow_execution(id_: UUID, execute_for: FlowExecutionCreateRequestExecuteForEnumOrStr, contact_list: list[PatchedContactEdit | PatchedContactEditDict], *, has_priority: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `execute_for`, `contact_list`
- **Params**: `id_` — path `id` · `execute_for` — form field · `contact_list` — form field · `has_priority` — form field
- **Returns (parsed)**: `FlowExecutionEdit`
- **Returns (raw)**: `ApiResult[FlowExecutionEdit, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `FlowExecutionCreateRequestExecuteForEnumOrStr` | `activecampaign/models/enums/flow_execution_create_request_execute_for_enum.py` |
| `PatchedContactEdit` | `activecampaign/models/patched_contact_edit.py` |
| `PatchedContactEditDict` | `activecampaign/models/patched_contact_edit.py` |
| `FlowExecutionEdit` | `activecampaign/models/flow_execution_edit.py` |

### client.flows.get_flow_execution

- **Route**: `GET /channel/whatsapp/flow-execution/{id}`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def get_flow_execution(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FlowExecutionReadDetail`
- **Returns (raw)**: `ApiResult[FlowExecutionReadDetail, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `FlowExecutionReadDetail` | `activecampaign/models/flow_execution_read_detail.py` |

### client.flows.get_flow_execution_contact

- **Route**: `GET /channel/whatsapp/flow-execution-contact/{id}`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def get_flow_execution_contact(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FlowExecutionContactReadDetail`
- **Returns (raw)**: `ApiResult[FlowExecutionContactReadDetail, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `FlowExecutionContactReadDetail` | `activecampaign/models/flow_execution_contact_read_detail.py` |

### client.flows.list_flow_execution

- **Route**: `GET /channel/whatsapp/flow-execution`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def list_flow_execution(*, flow: UUID | None = None, flow_version: UUID | None = None, page: int | None = None, search: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `flow` — query · `flow_version` — query · `page` — query · `search` — query
- **Returns (parsed)**: `PaginatedFlowExecutionListList`
- **Returns (raw)**: `ApiResult[PaginatedFlowExecutionListList, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PaginatedFlowExecutionListList` | `activecampaign/models/paginated_flow_execution_list_list.py` |

### client.flows.list_flow_execution_contact

- **Route**: `GET /channel/whatsapp/flow-execution-contact`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def list_flow_execution_contact(*, contact: UUID | None = None, execution_steps_step_id: UUID | None = None, flow: UUID | None = None, flow_execution: UUID | None = None, flow_version: UUID | None = None, id_: UUID | None = None, is_active: bool | None = None, page: int | None = None, page_size: int | None = None, search: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `contact` — query · `execution_steps_step_id` — query `execution_steps__step_id` · `flow` — query · `flow_execution` — query · `flow_version` — query · `id_` — query `id` · `is_active` — query · `page` — query · `page_size` — query · `search` — query
- **Returns (parsed)**: `PaginatedFlowExecutionContactListSimpleList`
- **Returns (raw)**: `ApiResult[PaginatedFlowExecutionContactListSimpleList, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PaginatedFlowExecutionContactListSimpleList` | `activecampaign/models/paginated_flow_execution_contact_list_simple_list.py` |


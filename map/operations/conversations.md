<!-- Generated file — do not edit; regenerated with the SDK. -->

# Conversations — operations

Accessor: `client.conversations` · Source: `activecampaign/apis/conversations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.conversations.list_conversations

- **Route**: `GET /channel/whatsapp/inbox/conversation`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def list_conversations(*, contact: UUID | None = None, page: int | None = None, page_size: int | None = None, search: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `contact` — query · `page` — query · `page_size` — query · `search` — query
- **Returns (parsed)**: `PaginatedConversationReadSimpleList`
- **Returns (raw)**: `ApiResult[PaginatedConversationReadSimpleList, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `PaginatedConversationReadSimpleList` | `activecampaign/models/paginated_conversation_read_simple_list.py` |

### client.conversations.partially_update_a_conversation

- **Route**: `PATCH /channel/whatsapp/inbox/conversation/{id}/update`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def partially_update_a_conversation(id_template: UUID, *, id_: str | None = None, contact: UUID | None = None, status: ConversationStatusEnumOrStr | None = None, assigned: list[UserBasicEdit | UserBasicEditDict] | None = None, tags: list[ConversationTag | ConversationTagDict] | None = None, created_on: RFC3339DateTime | None = None, source: ConversationSourceEnumOrStr | None = None, assigned_team: int | None = None, channel: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `id_` — form field `id` · `contact` — form field · `status` — form field · `assigned` — form field · `tags` — form field · `created_on` — form field · `source` — form field · `assigned_team` — form field · `channel` — form field
- **Returns (parsed)**: `ConversationEdit`
- **Returns (raw)**: `ApiResult[ConversationEdit, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ConversationStatusEnumOrStr` | `activecampaign/models/enums/conversation_status_enum.py` |
| `UserBasicEdit` | `activecampaign/models/user_basic_edit.py` |
| `UserBasicEditDict` | `activecampaign/models/user_basic_edit.py` |
| `ConversationTag` | `activecampaign/models/conversation_tag.py` |
| `ConversationTagDict` | `activecampaign/models/conversation_tag.py` |
| `ConversationSourceEnumOrStr` | `activecampaign/models/enums/conversation_source_enum.py` |
| `ConversationEdit` | `activecampaign/models/conversation_edit.py` |

### client.conversations.update_a_conversation

- **Route**: `PUT /channel/whatsapp/inbox/conversation/{id}/update`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def update_a_conversation(id_template: UUID, id_: str, contact: UUID, assigned: list[UserBasicEdit | UserBasicEditDict], created_on: RFC3339DateTime, source: ConversationSourceEnumOrStr, *, status: ConversationStatusEnumOrStr | None = None, tags: list[ConversationTag | ConversationTagDict] | None = None, assigned_team: int | None = None, channel: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`, `id_`, `contact`, `assigned`, `created_on`, `source`
- **Params**: `id_template` — path `id` · `id_` — form field `id` · `contact` — form field · `assigned` — form field · `created_on` — form field · `source` — form field · `status` — form field · `tags` — form field · `assigned_team` — form field · `channel` — form field
- **Returns (parsed)**: `ConversationEdit`
- **Returns (raw)**: `ApiResult[ConversationEdit, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `UserBasicEdit` | `activecampaign/models/user_basic_edit.py` |
| `UserBasicEditDict` | `activecampaign/models/user_basic_edit.py` |
| `ConversationSourceEnumOrStr` | `activecampaign/models/enums/conversation_source_enum.py` |
| `ConversationStatusEnumOrStr` | `activecampaign/models/enums/conversation_status_enum.py` |
| `ConversationTag` | `activecampaign/models/conversation_tag.py` |
| `ConversationTagDict` | `activecampaign/models/conversation_tag.py` |
| `ConversationEdit` | `activecampaign/models/conversation_edit.py` |


<!-- Generated file — do not edit; regenerated with the SDK. -->

# Templates — operations

Accessor: `client.templates` · Source: `activecampaign/apis/templates.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.templates.delete_whats_app_template

- **Route**: `DELETE /channel/whatsapp/channels/whatsapp/template/{id}`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def delete_whats_app_template(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

### client.templates.get_whats_app_template

- **Route**: `GET /channel/whatsapp/channels/whatsapp/template/{id}`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def get_whats_app_template(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `WhatsAppTemplateRead`
- **Returns (raw)**: `ApiResult[WhatsAppTemplateRead, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `WhatsAppTemplateRead` | `activecampaign/models/whats_app_template_read.py` |

### client.templates.list_whats_app_templates

- **Route**: `GET /channel/whatsapp/channels/whatsapp/template`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def list_whats_app_templates(*, category: CategoryActivecampaignTemplatesApiOrStr | None = None, category_in: list[str] | None = None, channel: int | None = None, channel_in: list[int] | None = None, ordering: str | None = None, page: int | None = None, page_size: int | None = None, search: str | None = None, status: StatusActivecampaignTemplatesApiOrStr | None = None, status_in: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `category` — query · `category_in` — query `category__in` (comma-separated) · `channel` — query · `channel_in` — query `channel__in` (comma-separated) · `ordering` — query · `page` — query · `page_size` — query · `search` — query · `status` — query · `status_in` — query `status__in` (comma-separated)
- **Returns (parsed)**: `PaginatedWhatsAppTemplateSimpleReadList`
- **Returns (raw)**: `ApiResult[PaginatedWhatsAppTemplateSimpleReadList, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `CategoryActivecampaignTemplatesApiOrStr` | `activecampaign/models/enums/category_activecampaign_templates_api.py` |
| `StatusActivecampaignTemplatesApiOrStr` | `activecampaign/models/enums/status_activecampaign_templates_api.py` |
| `PaginatedWhatsAppTemplateSimpleReadList` | `activecampaign/models/paginated_whats_app_template_simple_read_list.py` |

### client.templates.send_a_whats_app_template_message

- **Route**: `POST /channel/whatsapp/channels/whatsapp/template/{id}/send`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def send_a_whats_app_template_message(id_: UUID, phone: str, *, variables: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `phone`
- **Params**: `id_` — path `id` · `phone` — form field · `variables` — form field
- **Returns (parsed)**: `WhatsAppTemplateSendPublicResponse`
- **Returns (raw)**: `ApiResult[WhatsAppTemplateSendPublicResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `WhatsAppTemplateSendPublicResponse` | `activecampaign/models/whats_app_template_send_public_response.py` |

### client.templates.channels_whatsapp_template_update

- **Route**: `PUT /channel/whatsapp/channels/whatsapp/template/{id}`
- **Auth**: `token_auth`
- **Server**: `default_whats_app_conversations_api`
- **Signature**: `def channels_whatsapp_template_update(id_template: UUID, name: str, language: LanguageEnumOrStr, id_: UUID, category: CategoryEnumOrStr, channel: SimpleChannel | SimpleChannelDict, *, components: FileInput | None = None, status: WhatsAppTemplateStatusEnumOrStr | None = None, rejected_reason: str | None = None, is_deleted: bool | None = None, is_sample: bool | None = None, show_in_sandbox: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`, `name`, `language`, `id_`, `category`, `channel`
- **Params**: `id_template` — path `id` · `name` — form field · `language` — form field · `id_` — form field `id` · `category` — form field · `channel` — form field · `components` — form field · `status` — form field · `rejected_reason` — form field · `is_deleted` — form field · `is_sample` — form field · `show_in_sandbox` — form field
- **Returns (parsed)**: `WhatsAppTemplateRead`
- **Returns (raw)**: `ApiResult[WhatsAppTemplateRead, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `LanguageEnumOrStr` | `activecampaign/models/enums/language_enum.py` |
| `CategoryEnumOrStr` | `activecampaign/models/enums/category_enum.py` |
| `SimpleChannel` | `activecampaign/models/simple_channel.py` |
| `SimpleChannelDict` | `activecampaign/models/simple_channel.py` |
| `WhatsAppTemplateStatusEnumOrStr` | `activecampaign/models/enums/whats_app_template_status_enum.py` |
| `WhatsAppTemplateRead` | `activecampaign/models/whats_app_template_read.py` |

### client.templates.retrieve_a_template

- **Route**: `GET /templates/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_template(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `TemplatesResponse`
- **Returns (raw)**: `ApiResult[TemplatesResponse, RetrieveATemplateErrorBody]`
- **Error**: `RetrieveATemplateErrorBody` — **Case A (typed)**
- **Error arms**: `Templates404ErrorRetrieveATemplate` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TemplatesResponse` | `activecampaign/models/templates_response.py` |
| `RetrieveATemplateErrorBody` | `activecampaign/errors/retrieve_a_template_error.py` |
| `Templates404ErrorRetrieveATemplate` | `activecampaign/models/templates404_error_retrieve_a_template.py` |


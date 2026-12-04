<!-- Generated file — do not edit; regenerated with the SDK. -->

# Messages — operations

Accessor: `client.messages` · Source: `activecampaign/apis/messages.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.messages.create_a_new_message

- **Route**: `POST /messages`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_new_message(*, body: MessagesRequest | MessagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `MessagesResponse`
- **Returns (raw)**: `ApiResult[MessagesResponse, CreateANewMessageErrorBody]`
- **Error**: `CreateANewMessageErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MessagesRequest` | `activecampaign/models/messages_request.py` |
| `MessagesRequestDict` | `activecampaign/models/messages_request.py` |
| `MessagesResponse` | `activecampaign/models/messages_response.py` |
| `CreateANewMessageErrorBody` | `activecampaign/errors/create_a_new_message_error.py` |

### client.messages.delete_a_message

- **Route**: `DELETE /messages/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_message(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAMessageErrorBody]`
- **Error**: `DeleteAMessageErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAMessageErrorBody` | `activecampaign/errors/delete_a_message_error.py` |

### client.messages.list_all_messages

- **Route**: `GET /messages`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_messages(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `MessagesResponseListAllMessages`
- **Returns (raw)**: `ApiResult[MessagesResponseListAllMessages, ListAllMessagesErrorBody]`
- **Error**: `ListAllMessagesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MessagesResponseListAllMessages` | `activecampaign/models/messages_response_list_all_messages.py` |
| `ListAllMessagesErrorBody` | `activecampaign/errors/list_all_messages_error.py` |

### client.messages.retrieve_a_message

- **Route**: `GET /messages/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_message(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `MessagesResponseRetrieveAMessage`
- **Returns (raw)**: `ApiResult[MessagesResponseRetrieveAMessage, RetrieveAMessageErrorBody]`
- **Error**: `RetrieveAMessageErrorBody` — **Case A (typed)**
- **Error arms**: `Messages404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MessagesResponseRetrieveAMessage` | `activecampaign/models/messages_response_retrieve_a_message.py` |
| `RetrieveAMessageErrorBody` | `activecampaign/errors/retrieve_a_message_error.py` |
| `Messages404ErrorModel` | `activecampaign/models/messages404_error_model.py` |

### client.messages.update_a_message

- **Route**: `PUT /messages/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_message(id_: str, *, body: MessagesRequestUpdateAMessage | MessagesRequestUpdateAMessageDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `MessagesResponseUpdateAMessage`
- **Returns (raw)**: `ApiResult[MessagesResponseUpdateAMessage, UpdateAMessageErrorBody]`
- **Error**: `UpdateAMessageErrorBody` — **Case A (typed)**
- **Error arms**: `Messages404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MessagesRequestUpdateAMessage` | `activecampaign/models/messages_request_update_a_message.py` |
| `MessagesRequestUpdateAMessageDict` | `activecampaign/models/messages_request_update_a_message.py` |
| `MessagesResponseUpdateAMessage` | `activecampaign/models/messages_response_update_a_message.py` |
| `UpdateAMessageErrorBody` | `activecampaign/errors/update_a_message_error.py` |
| `Messages404ErrorModel` | `activecampaign/models/messages404_error_model.py` |


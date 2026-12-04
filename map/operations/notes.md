<!-- Generated file — do not edit; regenerated with the SDK. -->

# Notes — operations

Accessor: `client.notes` · Source: `activecampaign/apis/notes.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.notes.create_a_note

- **Route**: `POST /notes`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_note(*, body: NotesRequest | NotesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `NotesResponseCreateANote`
- **Returns (raw)**: `ApiResult[NotesResponseCreateANote, CreateANoteErrorBody]`
- **Error**: `CreateANoteErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NotesRequest` | `activecampaign/models/notes_request.py` |
| `NotesRequestDict` | `activecampaign/models/notes_request.py` |
| `NotesResponseCreateANote` | `activecampaign/models/notes_response_create_a_note.py` |
| `CreateANoteErrorBody` | `activecampaign/errors/create_a_note_error.py` |

### client.notes.delete_note

- **Route**: `DELETE /notes/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_note(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteNoteErrorBody]`
- **Error**: `DeleteNoteErrorBody` — **Case A (typed)**
- **Error arms**: `Notes403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteNoteErrorBody` | `activecampaign/errors/delete_note_error.py` |
| `Notes403ErrorModel` | `activecampaign/models/notes403_error_model.py` |

### client.notes.retrieve_a_note

- **Route**: `GET /notes/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_note(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `NotesResponseRetrieveANote`
- **Returns (raw)**: `ApiResult[NotesResponseRetrieveANote, RetrieveANoteErrorBody]`
- **Error**: `RetrieveANoteErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NotesResponseRetrieveANote` | `activecampaign/models/notes_response_retrieve_a_note.py` |
| `RetrieveANoteErrorBody` | `activecampaign/errors/retrieve_a_note_error.py` |

### client.notes.retrieve_list_of_all_notes

- **Route**: `GET /notes`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_list_of_all_notes(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `NotesResponse`
- **Returns (raw)**: `ApiResult[NotesResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `NotesResponse` | `activecampaign/models/notes_response.py` |

### client.notes.update_a_note

- **Route**: `PUT /notes/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_note(id_: str, *, body: NotesRequestUpdateANote | NotesRequestUpdateANoteDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `NotesResponseUpdateANote`
- **Returns (raw)**: `ApiResult[NotesResponseUpdateANote, UpdateANoteErrorBody]`
- **Error**: `UpdateANoteErrorBody` — **Case A (typed)**
- **Error arms**: `Notes403ErrorModel` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NotesRequestUpdateANote` | `activecampaign/models/notes_request_update_a_note.py` |
| `NotesRequestUpdateANoteDict` | `activecampaign/models/notes_request_update_a_note.py` |
| `NotesResponseUpdateANote` | `activecampaign/models/notes_response_update_a_note.py` |
| `UpdateANoteErrorBody` | `activecampaign/errors/update_a_note_error.py` |
| `Notes403ErrorModel` | `activecampaign/models/notes403_error_model.py` |


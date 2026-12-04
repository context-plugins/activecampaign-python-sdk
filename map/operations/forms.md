<!-- Generated file — do not edit; regenerated with the SDK. -->

# Forms — operations

Accessor: `client.forms` · Source: `activecampaign/apis/forms.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.forms.delete_forms_id

- **Route**: `DELETE /forms/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_forms_id(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.forms.forms_1

- **Route**: `GET /forms`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def forms_1(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `FormsResponseForms1`
- **Returns (raw)**: `ApiResult[FormsResponseForms1, Forms1ErrorBody]`
- **Error**: `Forms1ErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormsResponseForms1` | `activecampaign/models/forms_response_forms1.py` |
| `Forms1ErrorBody` | `activecampaign/errors/forms1_error.py` |

### client.forms.post_formoptin

- **Route**: `POST /form/optin`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def post_formoptin(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

### client.forms.post_forms

- **Route**: `POST /forms`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def post_forms(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

### client.forms.put_forms_id

- **Route**: `PUT /forms/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def put_forms_id(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

### client.forms.retrieve_forms

- **Route**: `GET /forms/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_forms(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FormsResponse`
- **Returns (raw)**: `ApiResult[FormsResponse, RetrieveFormsErrorBody]`
- **Error**: `RetrieveFormsErrorBody` — **Case A (typed)**
- **Error arms**: `Forms403ErrorRetrieveForms` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormsResponse` | `activecampaign/models/forms_response.py` |
| `RetrieveFormsErrorBody` | `activecampaign/errors/retrieve_forms_error.py` |
| `Forms403ErrorRetrieveForms` | `activecampaign/models/forms403_error_retrieve_forms.py` |


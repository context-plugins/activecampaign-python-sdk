<!-- Generated file — do not edit; regenerated with the SDK. -->

# SavedResponses — operations

Accessor: `client.saved_responses` · Source: `activecampaign/apis/saved_responses.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.saved_responses.get_a_savedresponse

- **Route**: `GET /savedResponses/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_a_savedresponse(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `SavedResponsesResponseGetASavedresponse`
- **Returns (raw)**: `ApiResult[SavedResponsesResponseGetASavedresponse, GetASavedresponseErrorBody]`
- **Error**: `GetASavedresponseErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SavedResponsesResponseGetASavedresponse` | `activecampaign/models/saved_responses_response_get_a_savedresponse.py` |
| `GetASavedresponseErrorBody` | `activecampaign/errors/get_a_savedresponse_error.py` |

### client.saved_responses.list_all_saved_responses

- **Route**: `GET /savedResponses`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_saved_responses(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `SavedResponsesResponseListAllSavedResponses`
- **Returns (raw)**: `ApiResult[SavedResponsesResponseListAllSavedResponses, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `SavedResponsesResponseListAllSavedResponses` | `activecampaign/models/saved_responses_response_list_all_saved_responses.py` |

### client.saved_responses.retrieve_a_savedresponse

- **Route**: `DELETE /savedResponses/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_savedresponse(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RetrieveASavedresponseErrorBody]`
- **Error**: `RetrieveASavedresponseErrorBody` — **Case A (typed)**
- **Error arms**: `SavedResponses404ErrorRetrieveASavedresponse` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RetrieveASavedresponseErrorBody` | `activecampaign/errors/retrieve_a_savedresponse_error.py` |
| `SavedResponses404ErrorRetrieveASavedresponse` | `activecampaign/models/saved_responses404_error_retrieve_a_savedresponse.py` |

### client.saved_responses.saved_responses

- **Route**: `POST /savedResponses`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def saved_responses(*, body: SavedResponsesRequest | SavedResponsesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SavedResponsesResponse`
- **Returns (raw)**: `ApiResult[SavedResponsesResponse, SavedResponsesErrorBody]`
- **Error**: `SavedResponsesErrorBody` — **Case A (typed)**
- **Error arms**: `SavedResponses422ErrorSavedResponses` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SavedResponsesRequest` | `activecampaign/models/saved_responses_request.py` |
| `SavedResponsesRequestDict` | `activecampaign/models/saved_responses_request.py` |
| `SavedResponsesResponse` | `activecampaign/models/saved_responses_response.py` |
| `SavedResponsesErrorBody` | `activecampaign/errors/saved_responses_error.py` |
| `SavedResponses422ErrorSavedResponses` | `activecampaign/models/saved_responses422_error_saved_responses.py` |

### client.saved_responses.update_a_saved_response

- **Route**: `PUT /savedResponses/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_saved_response(id_: int, *, body: SavedResponsesRequestUpdateASavedResponse | SavedResponsesRequestUpdateASavedResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `SavedResponsesResponseUpdateASavedResponse`
- **Returns (raw)**: `ApiResult[SavedResponsesResponseUpdateASavedResponse, UpdateASavedResponseErrorBody]`
- **Error**: `UpdateASavedResponseErrorBody` — **Case A (typed)**
- **Error arms**: `SavedResponses422ErrorUpdateASavedResponseModel` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SavedResponsesRequestUpdateASavedResponse` | `activecampaign/models/saved_responses_request_update_a_saved_response.py` |
| `SavedResponsesRequestUpdateASavedResponseDict` | `activecampaign/models/saved_responses_request_update_a_saved_response.py` |
| `SavedResponsesResponseUpdateASavedResponse` | `activecampaign/models/saved_responses_response_update_a_saved_response.py` |
| `UpdateASavedResponseErrorBody` | `activecampaign/errors/update_a_saved_response_error.py` |
| `SavedResponses422ErrorUpdateASavedResponseModel` | `activecampaign/models/saved_responses422_error_update_a_saved_response_model.py` |


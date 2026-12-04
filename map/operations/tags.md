<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `activecampaign/apis/tags.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.create_a_new_tag

- **Route**: `POST /tags`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_new_tag(*, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TagsResponse`
- **Returns (raw)**: `ApiResult[TagsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `TagsRequest` | `activecampaign/models/tags_request.py` |
| `TagsRequestDict` | `activecampaign/models/tags_request.py` |
| `TagsResponse` | `activecampaign/models/tags_response.py` |

### client.tags.delete_a_tag

- **Route**: `DELETE /tags/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_tag(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteATagErrorBody]`
- **Error**: `DeleteATagErrorBody` — **Case A (typed)**
- **Error arms**: `Tags404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteATagErrorBody` | `activecampaign/errors/delete_a_tag_error.py` |
| `Tags404ErrorModel` | `activecampaign/models/tags404_error_model.py` |

### client.tags.retrieve_a_tag

- **Route**: `GET /tags/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_tag(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `TagsResponseRetrieveATag`
- **Returns (raw)**: `ApiResult[TagsResponseRetrieveATag, RetrieveATagErrorBody]`
- **Error**: `RetrieveATagErrorBody` — **Case A (typed)**
- **Error arms**: `Tags404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsResponseRetrieveATag` | `activecampaign/models/tags_response_retrieve_a_tag.py` |
| `RetrieveATagErrorBody` | `activecampaign/errors/retrieve_a_tag_error.py` |
| `Tags404ErrorModel` | `activecampaign/models/tags404_error_model.py` |

### client.tags.retrieve_all_tags

- **Route**: `GET /tags`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_all_tags(*, search: str | None = None, filters_search_operator: str | None = None, orders_search: OrdersSearchOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `search` — query · `filters_search_operator` — query `filters[search][<operator>]` · `orders_search` — query `orders[search]`
- **Returns (parsed)**: `TagsResponseRetrieveAllTags`
- **Returns (raw)**: `ApiResult[TagsResponseRetrieveAllTags, RetrieveAllTagsErrorBody]`
- **Error**: `RetrieveAllTagsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OrdersSearchOrStr` | `activecampaign/models/enums/orders_search.py` |
| `TagsResponseRetrieveAllTags` | `activecampaign/models/tags_response_retrieve_all_tags.py` |
| `RetrieveAllTagsErrorBody` | `activecampaign/errors/retrieve_all_tags_error.py` |

### client.tags.update_a_tag

- **Route**: `PUT /tags/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_tag(id_: int, *, body: TagsRequestUpdateATag | TagsRequestUpdateATagDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `TagsResponse`
- **Returns (raw)**: `ApiResult[TagsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `TagsRequestUpdateATag` | `activecampaign/models/tags_request_update_a_tag.py` |
| `TagsRequestUpdateATagDict` | `activecampaign/models/tags_request_update_a_tag.py` |
| `TagsResponse` | `activecampaign/models/tags_response.py` |


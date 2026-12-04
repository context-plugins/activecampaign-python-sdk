<!-- Generated file — do not edit; regenerated with the SDK. -->

# Addresses — operations

Accessor: `client.addresses` · Source: `activecampaign/apis/addresses.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.addresses.create_an_address

- **Route**: `POST /addresses`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_an_address(*, body: AddressesRequest | AddressesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AddressesResponse`
- **Returns (raw)**: `ApiResult[AddressesResponse, CreateAnAddressErrorBody]`
- **Error**: `CreateAnAddressErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AddressesRequest` | `activecampaign/models/addresses_request.py` |
| `AddressesRequestDict` | `activecampaign/models/addresses_request.py` |
| `AddressesResponse` | `activecampaign/models/addresses_response.py` |
| `CreateAnAddressErrorBody` | `activecampaign/errors/create_an_address_error.py` |

### client.addresses.delete_an_address

- **Route**: `DELETE /addresses/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_an_address(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAnAddressErrorBody]`
- **Error**: `DeleteAnAddressErrorBody` — **Case A (typed)**
- **Error arms**: `Addresses404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAnAddressErrorBody` | `activecampaign/errors/delete_an_address_error.py` |
| `Addresses404ErrorModel` | `activecampaign/models/addresses404_error_model.py` |

### client.addresses.delete_an_addressgroup

- **Route**: `DELETE /addressGroups/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_an_addressgroup(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAnAddressgroupErrorBody]`
- **Error**: `DeleteAnAddressgroupErrorBody` — **Case A (typed)**
- **Error arms**: `AddressGroups404ErrorDeleteAnAddressgroup` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAnAddressgroupErrorBody` | `activecampaign/errors/delete_an_addressgroup_error.py` |
| `AddressGroups404ErrorDeleteAnAddressgroup` | `activecampaign/models/address_groups404_error_delete_an_addressgroup.py` |

### client.addresses.delete_an_addresslist

- **Route**: `DELETE /addressLists/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_an_addresslist(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAnAddresslistErrorBody]`
- **Error**: `DeleteAnAddresslistErrorBody` — **Case A (typed)**
- **Error arms**: `AddressLists404ErrorDeleteAnAddresslist` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAnAddresslistErrorBody` | `activecampaign/errors/delete_an_addresslist_error.py` |
| `AddressLists404ErrorDeleteAnAddresslist` | `activecampaign/models/address_lists404_error_delete_an_addresslist.py` |

### client.addresses.list_all_addresses

- **Route**: `GET /addresses`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_addresses(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AddressesResponseListAllAddresses`
- **Returns (raw)**: `ApiResult[AddressesResponseListAllAddresses, ListAllAddressesErrorBody]`
- **Error**: `ListAllAddressesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AddressesResponseListAllAddresses` | `activecampaign/models/addresses_response_list_all_addresses.py` |
| `ListAllAddressesErrorBody` | `activecampaign/errors/list_all_addresses_error.py` |

### client.addresses.retrieve_an_address

- **Route**: `GET /addresses/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_an_address(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `AddressesResponseRetrieveAnAddress`
- **Returns (raw)**: `ApiResult[AddressesResponseRetrieveAnAddress, RetrieveAnAddressErrorBody]`
- **Error**: `RetrieveAnAddressErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AddressesResponseRetrieveAnAddress` | `activecampaign/models/addresses_response_retrieve_an_address.py` |
| `RetrieveAnAddressErrorBody` | `activecampaign/errors/retrieve_an_address_error.py` |

### client.addresses.update_an_address

- **Route**: `PUT /addresses/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_an_address(id_: int, *, body: AddressesRequest | AddressesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AddressesResponseUpdateAnAddress`
- **Returns (raw)**: `ApiResult[AddressesResponseUpdateAnAddress, UpdateAnAddressErrorBody]`
- **Error**: `UpdateAnAddressErrorBody` — **Case A (typed)**
- **Error arms**: `Addresses404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AddressesRequest` | `activecampaign/models/addresses_request.py` |
| `AddressesRequestDict` | `activecampaign/models/addresses_request.py` |
| `AddressesResponseUpdateAnAddress` | `activecampaign/models/addresses_response_update_an_address.py` |
| `UpdateAnAddressErrorBody` | `activecampaign/errors/update_an_address_error.py` |
| `Addresses404ErrorModel` | `activecampaign/models/addresses404_error_model.py` |


<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ecommerce — operations

Accessor: `client.ecommerce` · Source: `activecampaign/apis/ecommerce.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.ecommerce.create_customer

- **Route**: `POST /ecomCustomers`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_customer(*, body: EcomCustomersRequest | EcomCustomersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `EcomCustomersResponse`
- **Returns (raw)**: `ApiResult[EcomCustomersResponse, CreateCustomerErrorBody]`
- **Error**: `CreateCustomerErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EcomCustomersRequest` | `activecampaign/models/ecom_customers_request.py` |
| `EcomCustomersRequestDict` | `activecampaign/models/ecom_customers_request.py` |
| `EcomCustomersResponse` | `activecampaign/models/ecom_customers_response.py` |
| `CreateCustomerErrorBody` | `activecampaign/errors/create_customer_error.py` |

### client.ecommerce.create_order

- **Route**: `POST /ecomOrders`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_order(*, body: EcomOrdersRequest | EcomOrdersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `EcomOrdersResponse`
- **Returns (raw)**: `ApiResult[EcomOrdersResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `EcomOrdersRequest` | `activecampaign/models/ecom_orders_request.py` |
| `EcomOrdersRequestDict` | `activecampaign/models/ecom_orders_request.py` |
| `EcomOrdersResponse` | `activecampaign/models/ecom_orders_response.py` |

### client.ecommerce.delete_customer

- **Route**: `DELETE /ecomCustomers/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_customer(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCustomerErrorBody]`
- **Error**: `DeleteCustomerErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCustomerErrorBody` | `activecampaign/errors/delete_customer_error.py` |

### client.ecommerce.delete_order

- **Route**: `DELETE /ecomOrders/{ecomOrderId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_order(ecom_order_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ecom_order_id`
- **Params**: `ecom_order_id` — path `ecomOrderId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.ecommerce.get_customer

- **Route**: `GET /ecomCustomers/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_customer(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `EcomCustomersResponseGetCustomer`
- **Returns (raw)**: `ApiResult[EcomCustomersResponseGetCustomer, GetCustomerErrorBody]`
- **Error**: `GetCustomerErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EcomCustomersResponseGetCustomer` | `activecampaign/models/ecom_customers_response_get_customer.py` |
| `GetCustomerErrorBody` | `activecampaign/errors/get_customer_error.py` |

### client.ecommerce.get_order

- **Route**: `GET /ecomOrders/{ecomOrderId}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def get_order(ecom_order_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ecom_order_id`
- **Params**: `ecom_order_id` — path `ecomOrderId`
- **Returns (parsed)**: `EcomOrdersResponseGetOrder`
- **Returns (raw)**: `ApiResult[EcomOrdersResponseGetOrder, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `EcomOrdersResponseGetOrder` | `activecampaign/models/ecom_orders_response_get_order.py` |

### client.ecommerce.list_all_customers

- **Route**: `GET /ecomCustomers`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_customers(*, filters_email: str | None = None, filters_externalid: str | None = None, filters_connectionid: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_email` — query `filters[email]` · `filters_externalid` — query `filters[externalid]` · `filters_connectionid` — query `filters[connectionid]`
- **Returns (parsed)**: `EcomCustomersResponseListAllCustomers`
- **Returns (raw)**: `ApiResult[EcomCustomersResponseListAllCustomers, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `EcomCustomersResponseListAllCustomers` | `activecampaign/models/ecom_customers_response_list_all_customers.py` |

### client.ecommerce.list_all_orders

- **Route**: `GET /ecomOrders`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_orders(*, filters_connectionid: int | None = None, filters_externalid: int | None = None, filters_externalcheckoutid: str | None = None, filters_email: str | None = None, filters_state: int | None = None, filters_customerid: str | None = None, filters_external_created_date: Date | None = None, orders_connectionid: int | None = None, orders_externalid: int | None = None, orders_externalcheckoutid: str | None = None, orders_email: str | None = None, orders_state: int | None = None, orders_customerid: str | None = None, orders_external_created_date: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_connectionid` — query `filters[connectionid]` · `filters_externalid` — query `filters[externalid]` · `filters_externalcheckoutid` — query `filters[externalcheckoutid]` · `filters_email` — query `filters[email]` · `filters_state` — query `filters[state]` · `filters_customerid` — query `filters[customerid]` · `filters_external_created_date` — query `filters[external_created_date]` · `orders_connectionid` — query `orders[connectionid]` · `orders_externalid` — query `orders[externalid]` · `orders_externalcheckoutid` — query `orders[externalcheckoutid]` · `orders_email` — query `orders[email]` · `orders_state` — query `orders[state]` · `orders_customerid` — query `orders[customerid]` · `orders_external_created_date` — query `orders[external_created_date]`
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, ListAllOrdersErrorBody]`
- **Error**: `ListAllOrdersErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAllOrdersErrorBody` | `activecampaign/errors/list_all_orders_error.py` |

### client.ecommerce.list_ecomorderproducts

- **Route**: `GET /ecomOrderProducts`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_ecomorderproducts(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `EcomOrderProductsResponse`
- **Returns (raw)**: `ApiResult[EcomOrderProductsResponse, ListEcomorderproductsErrorBody]`
- **Error**: `ListEcomorderproductsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EcomOrderProductsResponse` | `activecampaign/models/ecom_order_products_response.py` |
| `ListEcomorderproductsErrorBody` | `activecampaign/errors/list_ecomorderproducts_error.py` |

### client.ecommerce.list_products_for_order

- **Route**: `GET /ecomOrders/{id}/orderProducts`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_products_for_order(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `EcomOrdersOrderProductsResponse`
- **Returns (raw)**: `ApiResult[EcomOrdersOrderProductsResponse, ListProductsForOrderErrorBody]`
- **Error**: `ListProductsForOrderErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EcomOrdersOrderProductsResponse` | `activecampaign/models/ecom_orders_order_products_response.py` |
| `ListProductsForOrderErrorBody` | `activecampaign/errors/list_products_for_order_error.py` |

### client.ecommerce.retrieve_an_ecomorderproduct

- **Route**: `GET /ecomOrderProducts/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_an_ecomorderproduct(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `EcomOrderProductsResponseRetrieveAnEcomorderproduct`
- **Returns (raw)**: `ApiResult[EcomOrderProductsResponseRetrieveAnEcomorderproduct, RetrieveAnEcomorderproductErrorBody]`
- **Error**: `RetrieveAnEcomorderproductErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `EcomOrderProducts404ErrorRetrieveAnEcomorderproduct` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EcomOrderProductsResponseRetrieveAnEcomorderproduct` | `activecampaign/models/ecom_order_products_response_retrieve_an_ecomorderproduct.py` |
| `RetrieveAnEcomorderproductErrorBody` | `activecampaign/errors/retrieve_an_ecomorderproduct_error.py` |
| `EcomOrderProducts404ErrorRetrieveAnEcomorderproduct` | `activecampaign/models/ecom_order_products404_error_retrieve_an_ecomorderproduct.py` |

### client.ecommerce.update_customer

- **Route**: `PUT /ecomCustomers/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_customer(id_: str, *, body: EcomCustomersRequestUpdateCustomer | EcomCustomersRequestUpdateCustomerDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `EcomCustomersResponseUpdateCustomer`
- **Returns (raw)**: `ApiResult[EcomCustomersResponseUpdateCustomer, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `EcomCustomersRequestUpdateCustomer` | `activecampaign/models/ecom_customers_request_update_customer.py` |
| `EcomCustomersRequestUpdateCustomerDict` | `activecampaign/models/ecom_customers_request_update_customer.py` |
| `EcomCustomersResponseUpdateCustomer` | `activecampaign/models/ecom_customers_response_update_customer.py` |

### client.ecommerce.update_order

- **Route**: `PUT /ecomOrders/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_order(id_: str, *, body: EcomOrdersRequestUpdateOrder | EcomOrdersRequestUpdateOrderDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `EcomOrdersResponseUpdateOrder`
- **Returns (raw)**: `ApiResult[EcomOrdersResponseUpdateOrder, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `EcomOrdersRequestUpdateOrder` | `activecampaign/models/ecom_orders_request_update_order.py` |
| `EcomOrdersRequestUpdateOrderDict` | `activecampaign/models/ecom_orders_request_update_order.py` |
| `EcomOrdersResponseUpdateOrder` | `activecampaign/models/ecom_orders_response_update_order.py` |


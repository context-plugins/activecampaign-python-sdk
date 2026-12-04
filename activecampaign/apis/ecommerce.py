from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.create_customer_error import CreateCustomerErrorBody, create_customer_error_mapper
from ..errors.delete_customer_error import DeleteCustomerErrorBody, delete_customer_error_mapper
from ..errors.get_customer_error import GetCustomerErrorBody, get_customer_error_mapper
from ..errors.list_all_orders_error import ListAllOrdersErrorBody, list_all_orders_error_mapper
from ..errors.list_ecomorderproducts_error import ListEcomorderproductsErrorBody, list_ecomorderproducts_error_mapper
from ..errors.list_products_for_order_error import ListProductsForOrderErrorBody, list_products_for_order_error_mapper
from ..errors.retrieve_an_ecomorderproduct_error import (
    RetrieveAnEcomorderproductErrorBody,
    retrieve_an_ecomorderproduct_error_mapper,
)
from ..models.ecom_customers_request import EcomCustomersRequest, EcomCustomersRequestDict
from ..models.ecom_customers_request_update_customer import (
    EcomCustomersRequestUpdateCustomer,
    EcomCustomersRequestUpdateCustomerDict,
)
from ..models.ecom_customers_response import EcomCustomersResponse
from ..models.ecom_customers_response_get_customer import EcomCustomersResponseGetCustomer
from ..models.ecom_customers_response_list_all_customers import EcomCustomersResponseListAllCustomers
from ..models.ecom_customers_response_update_customer import EcomCustomersResponseUpdateCustomer
from ..models.ecom_order_products_response import EcomOrderProductsResponse
from ..models.ecom_order_products_response_retrieve_an_ecomorderproduct import (
    EcomOrderProductsResponseRetrieveAnEcomorderproduct,
)
from ..models.ecom_orders_order_products_response import EcomOrdersOrderProductsResponse
from ..models.ecom_orders_request import EcomOrdersRequest, EcomOrdersRequestDict
from ..models.ecom_orders_request_update_order import EcomOrdersRequestUpdateOrder, EcomOrdersRequestUpdateOrderDict
from ..models.ecom_orders_response import EcomOrdersResponse
from ..models.ecom_orders_response_get_order import EcomOrdersResponseGetOrder
from ..models.ecom_orders_response_update_order import EcomOrdersResponseUpdateOrder
from ..server.server import Server


class Ecommerce:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EcommerceWithRawResponse(client, server, auth)

    def create_customer(
        self,
        *,
        body: EcomCustomersRequest | EcomCustomersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EcomCustomersResponse:
        """Create a new e-commerce customer resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.create_customer(body=body, request_options=request_options))

    def create_order(
        self,
        *,
        body: EcomOrdersRequest | EcomOrdersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EcomOrdersResponse:
        """Create a new e-commerce order resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_order(body=body, request_options=request_options))

    def delete_customer(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete an existing e-commerce customer resource.

        Args:
            id_: The id of the customer to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.delete_customer(id_, request_options=request_options))

    def delete_order(
        self, ecom_order_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing e-commerce order resource.

        Args:
            ecom_order_id: The id of the order to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_order(ecom_order_id, request_options=request_options))

    def get_customer(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> EcomCustomersResponseGetCustomer:
        """Retrieve an existing e-commerce customer resource.

        Args:
            id_: The id of the customer to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_customer(id_, request_options=request_options))

    def get_order(
        self, ecom_order_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> EcomOrdersResponseGetOrder:
        """Retrieve an existing e-commerce order resource.

        Args:
            ecom_order_id: The id of the order to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_order(ecom_order_id, request_options=request_options))

    def list_all_customers(
        self,
        *,
        filters_email: str | None = None,
        filters_externalid: str | None = None,
        filters_connectionid: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EcomCustomersResponseListAllCustomers:
        """List all e-commerce customer resources.

        Args:
            filters_email: Filter by the email address of a customer.
            filters_externalid: Filter by the id of the customer in the external service.
            filters_connectionid: Filter by the id of the connection object for the service where the customer
                originates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_all_customers(
                filters_email=filters_email,
                filters_externalid=filters_externalid,
                filters_connectionid=filters_connectionid,
                request_options=request_options,
            ),
        )

    def list_all_orders(
        self,
        *,
        filters_connectionid: int | None = None,
        filters_externalid: int | None = None,
        filters_externalcheckoutid: str | None = None,
        filters_email: str | None = None,
        filters_state: int | None = None,
        filters_customerid: str | None = None,
        filters_external_created_date: Date | None = None,
        orders_connectionid: int | None = None,
        orders_externalid: int | None = None,
        orders_externalcheckoutid: str | None = None,
        orders_email: str | None = None,
        orders_state: int | None = None,
        orders_customerid: str | None = None,
        orders_external_created_date: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """List all existing e-commerce order resources.

        Args:
            filters_connectionid: Filter by the connection id. Must be greater than 0.
            filters_externalid: Filter by the external id of the order.
            filters_externalcheckoutid: Filter by the external checkout id
            filters_email: Filter by the customer email address.
            filters_state: Filter by the state of the order. 0 = Pending, 1 = Completed, 2 = Abandoned, 3 = Recovered, 4
                = Waiting (Customer checked out but payment is not yet completed)
            filters_customerid: Filter by the customer id
            filters_external_created_date: Filter by the external created date
            orders_connectionid: Order by connection ID. Accepted values are ASC or DESC.
            orders_externalid: Order by external ID. Accepted values are ASC or DESC.
            orders_externalcheckoutid: Order by external checkout ID. Accepted values are ASC or DESC.
            orders_email: Order by email. Accepted values are ASC or DESC.
            orders_state: Order by state. Accepted values are ASC or DESC.
            orders_customerid: Order by customer ID. Accepted values are ASC or DESC.
            orders_external_created_date: Order by external created date. Accepted values are ASC or DESC.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_orders(
                filters_connectionid=filters_connectionid,
                filters_externalid=filters_externalid,
                filters_externalcheckoutid=filters_externalcheckoutid,
                filters_email=filters_email,
                filters_state=filters_state,
                filters_customerid=filters_customerid,
                filters_external_created_date=filters_external_created_date,
                orders_connectionid=orders_connectionid,
                orders_externalid=orders_externalid,
                orders_externalcheckoutid=orders_externalcheckoutid,
                orders_email=orders_email,
                orders_state=orders_state,
                orders_customerid=orders_customerid,
                orders_external_created_date=orders_external_created_date,
                request_options=request_options,
            ),
        )

    def list_ecomorderproducts(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> EcomOrderProductsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.list_ecomorderproducts(request_options=request_options))

    def list_products_for_order(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> EcomOrdersOrderProductsResponse:
        """Send a ``GET`` request.

        Args:
            id_: The ID of the order whose products you'd like returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.list_products_for_order(id_, request_options=request_options))

    def retrieve_an_ecomorderproduct(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> EcomOrderProductsResponseRetrieveAnEcomorderproduct:
        """Send a ``GET`` request.

        Args:
            id_: The ID of the product you'd like returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 ``error`` is ``dict[str, Any] | EcomOrderProducts404ErrorRetrieveAnEcomorderproduct |
                RawError``."""
        return unwrap(self._with_raw_response.retrieve_an_ecomorderproduct(id_, request_options=request_options))

    def update_customer(
        self,
        id_: str,
        *,
        body: EcomCustomersRequestUpdateCustomer | EcomCustomersRequestUpdateCustomerDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EcomCustomersResponseUpdateCustomer:
        """Update an existing e-commerce customer resource.

        Args:
            id_: The id of the customer to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_customer(id_, body=body, request_options=request_options))

    def update_order(
        self,
        id_: str,
        *,
        body: EcomOrdersRequestUpdateOrder | EcomOrdersRequestUpdateOrderDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EcomOrdersResponseUpdateOrder:
        """Update an existing ecommerce order/cart resource.

        Args:
            id_: The ID of the order to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_order(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> EcommerceWithRawResponse:
        return self._with_raw_response


class AsyncEcommerce:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEcommerceWithRawResponse(client, server, auth)

    async def create_customer(
        self,
        *,
        body: EcomCustomersRequest | EcomCustomersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EcomCustomersResponse:
        """Create a new e-commerce customer resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.create_customer(body=body, request_options=request_options))

    async def create_order(
        self,
        *,
        body: EcomOrdersRequest | EcomOrdersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EcomOrdersResponse:
        """Create a new e-commerce order resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_order(body=body, request_options=request_options))

    async def delete_customer(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing e-commerce customer resource.

        Args:
            id_: The id of the customer to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.delete_customer(id_, request_options=request_options))

    async def delete_order(
        self, ecom_order_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing e-commerce order resource.

        Args:
            ecom_order_id: The id of the order to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_order(ecom_order_id, request_options=request_options))

    async def get_customer(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EcomCustomersResponseGetCustomer:
        """Retrieve an existing e-commerce customer resource.

        Args:
            id_: The id of the customer to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_customer(id_, request_options=request_options))

    async def get_order(
        self, ecom_order_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EcomOrdersResponseGetOrder:
        """Retrieve an existing e-commerce order resource.

        Args:
            ecom_order_id: The id of the order to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_order(ecom_order_id, request_options=request_options))

    async def list_all_customers(
        self,
        *,
        filters_email: str | None = None,
        filters_externalid: str | None = None,
        filters_connectionid: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EcomCustomersResponseListAllCustomers:
        """List all e-commerce customer resources.

        Args:
            filters_email: Filter by the email address of a customer.
            filters_externalid: Filter by the id of the customer in the external service.
            filters_connectionid: Filter by the id of the connection object for the service where the customer
                originates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_customers(
                filters_email=filters_email,
                filters_externalid=filters_externalid,
                filters_connectionid=filters_connectionid,
                request_options=request_options,
            ),
        )

    async def list_all_orders(
        self,
        *,
        filters_connectionid: int | None = None,
        filters_externalid: int | None = None,
        filters_externalcheckoutid: str | None = None,
        filters_email: str | None = None,
        filters_state: int | None = None,
        filters_customerid: str | None = None,
        filters_external_created_date: Date | None = None,
        orders_connectionid: int | None = None,
        orders_externalid: int | None = None,
        orders_externalcheckoutid: str | None = None,
        orders_email: str | None = None,
        orders_state: int | None = None,
        orders_customerid: str | None = None,
        orders_external_created_date: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """List all existing e-commerce order resources.

        Args:
            filters_connectionid: Filter by the connection id. Must be greater than 0.
            filters_externalid: Filter by the external id of the order.
            filters_externalcheckoutid: Filter by the external checkout id
            filters_email: Filter by the customer email address.
            filters_state: Filter by the state of the order. 0 = Pending, 1 = Completed, 2 = Abandoned, 3 = Recovered, 4
                = Waiting (Customer checked out but payment is not yet completed)
            filters_customerid: Filter by the customer id
            filters_external_created_date: Filter by the external created date
            orders_connectionid: Order by connection ID. Accepted values are ASC or DESC.
            orders_externalid: Order by external ID. Accepted values are ASC or DESC.
            orders_externalcheckoutid: Order by external checkout ID. Accepted values are ASC or DESC.
            orders_email: Order by email. Accepted values are ASC or DESC.
            orders_state: Order by state. Accepted values are ASC or DESC.
            orders_customerid: Order by customer ID. Accepted values are ASC or DESC.
            orders_external_created_date: Order by external created date. Accepted values are ASC or DESC.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_orders(
                filters_connectionid=filters_connectionid,
                filters_externalid=filters_externalid,
                filters_externalcheckoutid=filters_externalcheckoutid,
                filters_email=filters_email,
                filters_state=filters_state,
                filters_customerid=filters_customerid,
                filters_external_created_date=filters_external_created_date,
                orders_connectionid=orders_connectionid,
                orders_externalid=orders_externalid,
                orders_externalcheckoutid=orders_externalcheckoutid,
                orders_email=orders_email,
                orders_state=orders_state,
                orders_customerid=orders_customerid,
                orders_external_created_date=orders_external_created_date,
                request_options=request_options,
            ),
        )

    async def list_ecomorderproducts(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EcomOrderProductsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.list_ecomorderproducts(request_options=request_options))

    async def list_products_for_order(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EcomOrdersOrderProductsResponse:
        """Send a ``GET`` request.

        Args:
            id_: The ID of the order whose products you'd like returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.list_products_for_order(id_, request_options=request_options))

    async def retrieve_an_ecomorderproduct(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EcomOrderProductsResponseRetrieveAnEcomorderproduct:
        """Send a ``GET`` request.

        Args:
            id_: The ID of the product you'd like returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 ``error`` is ``dict[str, Any] | EcomOrderProducts404ErrorRetrieveAnEcomorderproduct |
                RawError``."""
        return unwrap(await self._with_raw_response.retrieve_an_ecomorderproduct(id_, request_options=request_options))

    async def update_customer(
        self,
        id_: str,
        *,
        body: EcomCustomersRequestUpdateCustomer | EcomCustomersRequestUpdateCustomerDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EcomCustomersResponseUpdateCustomer:
        """Update an existing e-commerce customer resource.

        Args:
            id_: The id of the customer to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_customer(id_, body=body, request_options=request_options))

    async def update_order(
        self,
        id_: str,
        *,
        body: EcomOrdersRequestUpdateOrder | EcomOrdersRequestUpdateOrderDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EcomOrdersResponseUpdateOrder:
        """Update an existing ecommerce order/cart resource.

        Args:
            id_: The ID of the order to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_order(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEcommerceWithRawResponse:
        return self._with_raw_response


class EcommerceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_customer(
        self,
        *,
        body: EcomCustomersRequest | EcomCustomersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EcomCustomersResponse, CreateCustomerErrorBody]:
        """Create a new e-commerce customer resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ecomCustomers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EcomCustomersRequest | EcomCustomersRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[EcomCustomersResponse],
            error_mapper=create_customer_error_mapper,
            request_options=request_options,
        )

    def create_order(
        self,
        *,
        body: EcomOrdersRequest | EcomOrdersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EcomOrdersResponse, RawError]:
        """Create a new e-commerce order resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ecomOrders"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EcomOrdersRequest | EcomOrdersRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[EcomOrdersResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_customer(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomerErrorBody]:
        """Delete an existing e-commerce customer resource.

        Args:
            id_: The id of the customer to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ecomCustomers/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_customer_error_mapper,
            request_options=request_options,
        )

    def delete_order(
        self, ecom_order_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete an existing e-commerce order resource.

        Args:
            ecom_order_id: The id of the order to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ecomOrders/{ecomOrderId}"),
            path_params=[param[int]("ecomOrderId", ecom_order_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_customer(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EcomCustomersResponseGetCustomer, GetCustomerErrorBody]:
        """Retrieve an existing e-commerce customer resource.

        Args:
            id_: The id of the customer to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomCustomers/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[EcomCustomersResponseGetCustomer],
            error_mapper=get_customer_error_mapper,
            request_options=request_options,
        )

    def get_order(
        self, ecom_order_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EcomOrdersResponseGetOrder, RawError]:
        """Retrieve an existing e-commerce order resource.

        Args:
            ecom_order_id: The id of the order to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomOrders/{ecomOrderId}"),
            path_params=[param[int]("ecomOrderId", ecom_order_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[EcomOrdersResponseGetOrder],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_all_customers(
        self,
        *,
        filters_email: str | None = None,
        filters_externalid: str | None = None,
        filters_connectionid: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EcomCustomersResponseListAllCustomers, RawError]:
        """List all e-commerce customer resources.

        Args:
            filters_email: Filter by the email address of a customer.
            filters_externalid: Filter by the id of the customer in the external service.
            filters_connectionid: Filter by the id of the connection object for the service where the customer
                originates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomCustomers"),
            query_params=[
                param[str | None]("filters[email]", filters_email),
                param[str | None]("filters[externalid]", filters_externalid),
                param[str | None]("filters[connectionid]", filters_connectionid),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[EcomCustomersResponseListAllCustomers],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_all_orders(
        self,
        *,
        filters_connectionid: int | None = None,
        filters_externalid: int | None = None,
        filters_externalcheckoutid: str | None = None,
        filters_email: str | None = None,
        filters_state: int | None = None,
        filters_customerid: str | None = None,
        filters_external_created_date: Date | None = None,
        orders_connectionid: int | None = None,
        orders_externalid: int | None = None,
        orders_externalcheckoutid: str | None = None,
        orders_email: str | None = None,
        orders_state: int | None = None,
        orders_customerid: str | None = None,
        orders_external_created_date: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, ListAllOrdersErrorBody]:
        """List all existing e-commerce order resources.

        Args:
            filters_connectionid: Filter by the connection id. Must be greater than 0.
            filters_externalid: Filter by the external id of the order.
            filters_externalcheckoutid: Filter by the external checkout id
            filters_email: Filter by the customer email address.
            filters_state: Filter by the state of the order. 0 = Pending, 1 = Completed, 2 = Abandoned, 3 = Recovered, 4
                = Waiting (Customer checked out but payment is not yet completed)
            filters_customerid: Filter by the customer id
            filters_external_created_date: Filter by the external created date
            orders_connectionid: Order by connection ID. Accepted values are ASC or DESC.
            orders_externalid: Order by external ID. Accepted values are ASC or DESC.
            orders_externalcheckoutid: Order by external checkout ID. Accepted values are ASC or DESC.
            orders_email: Order by email. Accepted values are ASC or DESC.
            orders_state: Order by state. Accepted values are ASC or DESC.
            orders_customerid: Order by customer ID. Accepted values are ASC or DESC.
            orders_external_created_date: Order by external created date. Accepted values are ASC or DESC.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomOrders"),
            query_params=[
                param[int | None]("filters[connectionid]", filters_connectionid),
                param[int | None]("filters[externalid]", filters_externalid),
                param[str | None]("filters[externalcheckoutid]", filters_externalcheckoutid),
                param[str | None]("filters[email]", filters_email),
                param[int | None]("filters[state]", filters_state),
                param[str | None]("filters[customerid]", filters_customerid),
                param[Date | None]("filters[external_created_date]", filters_external_created_date),
                param[int | None]("orders[connectionid]", orders_connectionid),
                param[int | None]("orders[externalid]", orders_externalid),
                param[str | None]("orders[externalcheckoutid]", orders_externalcheckoutid),
                param[str | None]("orders[email]", orders_email),
                param[int | None]("orders[state]", orders_state),
                param[str | None]("orders[customerid]", orders_customerid),
                param[Date | None]("orders[external_created_date]", orders_external_created_date),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=list_all_orders_error_mapper,
            request_options=request_options,
        )

    def list_ecomorderproducts(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EcomOrderProductsResponse, ListEcomorderproductsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomOrderProducts"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[EcomOrderProductsResponse],
            error_mapper=list_ecomorderproducts_error_mapper,
            request_options=request_options,
        )

    def list_products_for_order(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EcomOrdersOrderProductsResponse, ListProductsForOrderErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The ID of the order whose products you'd like returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomOrders/{id}/orderProducts"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[EcomOrdersOrderProductsResponse],
            error_mapper=list_products_for_order_error_mapper,
            request_options=request_options,
        )

    def retrieve_an_ecomorderproduct(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EcomOrderProductsResponseRetrieveAnEcomorderproduct, RetrieveAnEcomorderproductErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The ID of the product you'd like returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomOrderProducts/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[EcomOrderProductsResponseRetrieveAnEcomorderproduct],
            error_mapper=retrieve_an_ecomorderproduct_error_mapper,
            request_options=request_options,
        )

    def update_customer(
        self,
        id_: str,
        *,
        body: EcomCustomersRequestUpdateCustomer | EcomCustomersRequestUpdateCustomerDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EcomCustomersResponseUpdateCustomer, RawError]:
        """Update an existing e-commerce customer resource.

        Args:
            id_: The id of the customer to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ecomCustomers/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EcomCustomersRequestUpdateCustomer | EcomCustomersRequestUpdateCustomerDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[EcomCustomersResponseUpdateCustomer],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_order(
        self,
        id_: str,
        *,
        body: EcomOrdersRequestUpdateOrder | EcomOrdersRequestUpdateOrderDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EcomOrdersResponseUpdateOrder, RawError]:
        """Update an existing ecommerce order/cart resource.

        Args:
            id_: The ID of the order to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ecomOrders/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EcomOrdersRequestUpdateOrder | EcomOrdersRequestUpdateOrderDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[EcomOrdersResponseUpdateOrder],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncEcommerceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_customer(
        self,
        *,
        body: EcomCustomersRequest | EcomCustomersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EcomCustomersResponse, CreateCustomerErrorBody]:
        """Create a new e-commerce customer resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ecomCustomers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EcomCustomersRequest | EcomCustomersRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[EcomCustomersResponse],
            error_mapper=create_customer_error_mapper,
            request_options=request_options,
        )

    async def create_order(
        self,
        *,
        body: EcomOrdersRequest | EcomOrdersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EcomOrdersResponse, RawError]:
        """Create a new e-commerce order resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ecomOrders"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EcomOrdersRequest | EcomOrdersRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[EcomOrdersResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_customer(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomerErrorBody]:
        """Delete an existing e-commerce customer resource.

        Args:
            id_: The id of the customer to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ecomCustomers/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_customer_error_mapper,
            request_options=request_options,
        )

    async def delete_order(
        self, ecom_order_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete an existing e-commerce order resource.

        Args:
            ecom_order_id: The id of the order to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ecomOrders/{ecomOrderId}"),
            path_params=[param[int]("ecomOrderId", ecom_order_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_customer(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EcomCustomersResponseGetCustomer, GetCustomerErrorBody]:
        """Retrieve an existing e-commerce customer resource.

        Args:
            id_: The id of the customer to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomCustomers/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[EcomCustomersResponseGetCustomer],
            error_mapper=get_customer_error_mapper,
            request_options=request_options,
        )

    async def get_order(
        self, ecom_order_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EcomOrdersResponseGetOrder, RawError]:
        """Retrieve an existing e-commerce order resource.

        Args:
            ecom_order_id: The id of the order to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomOrders/{ecomOrderId}"),
            path_params=[param[int]("ecomOrderId", ecom_order_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[EcomOrdersResponseGetOrder],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_all_customers(
        self,
        *,
        filters_email: str | None = None,
        filters_externalid: str | None = None,
        filters_connectionid: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EcomCustomersResponseListAllCustomers, RawError]:
        """List all e-commerce customer resources.

        Args:
            filters_email: Filter by the email address of a customer.
            filters_externalid: Filter by the id of the customer in the external service.
            filters_connectionid: Filter by the id of the connection object for the service where the customer
                originates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomCustomers"),
            query_params=[
                param[str | None]("filters[email]", filters_email),
                param[str | None]("filters[externalid]", filters_externalid),
                param[str | None]("filters[connectionid]", filters_connectionid),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[EcomCustomersResponseListAllCustomers],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_all_orders(
        self,
        *,
        filters_connectionid: int | None = None,
        filters_externalid: int | None = None,
        filters_externalcheckoutid: str | None = None,
        filters_email: str | None = None,
        filters_state: int | None = None,
        filters_customerid: str | None = None,
        filters_external_created_date: Date | None = None,
        orders_connectionid: int | None = None,
        orders_externalid: int | None = None,
        orders_externalcheckoutid: str | None = None,
        orders_email: str | None = None,
        orders_state: int | None = None,
        orders_customerid: str | None = None,
        orders_external_created_date: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, ListAllOrdersErrorBody]:
        """List all existing e-commerce order resources.

        Args:
            filters_connectionid: Filter by the connection id. Must be greater than 0.
            filters_externalid: Filter by the external id of the order.
            filters_externalcheckoutid: Filter by the external checkout id
            filters_email: Filter by the customer email address.
            filters_state: Filter by the state of the order. 0 = Pending, 1 = Completed, 2 = Abandoned, 3 = Recovered, 4
                = Waiting (Customer checked out but payment is not yet completed)
            filters_customerid: Filter by the customer id
            filters_external_created_date: Filter by the external created date
            orders_connectionid: Order by connection ID. Accepted values are ASC or DESC.
            orders_externalid: Order by external ID. Accepted values are ASC or DESC.
            orders_externalcheckoutid: Order by external checkout ID. Accepted values are ASC or DESC.
            orders_email: Order by email. Accepted values are ASC or DESC.
            orders_state: Order by state. Accepted values are ASC or DESC.
            orders_customerid: Order by customer ID. Accepted values are ASC or DESC.
            orders_external_created_date: Order by external created date. Accepted values are ASC or DESC.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomOrders"),
            query_params=[
                param[int | None]("filters[connectionid]", filters_connectionid),
                param[int | None]("filters[externalid]", filters_externalid),
                param[str | None]("filters[externalcheckoutid]", filters_externalcheckoutid),
                param[str | None]("filters[email]", filters_email),
                param[int | None]("filters[state]", filters_state),
                param[str | None]("filters[customerid]", filters_customerid),
                param[Date | None]("filters[external_created_date]", filters_external_created_date),
                param[int | None]("orders[connectionid]", orders_connectionid),
                param[int | None]("orders[externalid]", orders_externalid),
                param[str | None]("orders[externalcheckoutid]", orders_externalcheckoutid),
                param[str | None]("orders[email]", orders_email),
                param[int | None]("orders[state]", orders_state),
                param[str | None]("orders[customerid]", orders_customerid),
                param[Date | None]("orders[external_created_date]", orders_external_created_date),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=list_all_orders_error_mapper,
            request_options=request_options,
        )

    async def list_ecomorderproducts(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EcomOrderProductsResponse, ListEcomorderproductsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomOrderProducts"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[EcomOrderProductsResponse],
            error_mapper=list_ecomorderproducts_error_mapper,
            request_options=request_options,
        )

    async def list_products_for_order(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EcomOrdersOrderProductsResponse, ListProductsForOrderErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The ID of the order whose products you'd like returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomOrders/{id}/orderProducts"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[EcomOrdersOrderProductsResponse],
            error_mapper=list_products_for_order_error_mapper,
            request_options=request_options,
        )

    async def retrieve_an_ecomorderproduct(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EcomOrderProductsResponseRetrieveAnEcomorderproduct, RetrieveAnEcomorderproductErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The ID of the product you'd like returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ecomOrderProducts/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[EcomOrderProductsResponseRetrieveAnEcomorderproduct],
            error_mapper=retrieve_an_ecomorderproduct_error_mapper,
            request_options=request_options,
        )

    async def update_customer(
        self,
        id_: str,
        *,
        body: EcomCustomersRequestUpdateCustomer | EcomCustomersRequestUpdateCustomerDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EcomCustomersResponseUpdateCustomer, RawError]:
        """Update an existing e-commerce customer resource.

        Args:
            id_: The id of the customer to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ecomCustomers/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EcomCustomersRequestUpdateCustomer | EcomCustomersRequestUpdateCustomerDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[EcomCustomersResponseUpdateCustomer],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_order(
        self,
        id_: str,
        *,
        body: EcomOrdersRequestUpdateOrder | EcomOrdersRequestUpdateOrderDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EcomOrdersResponseUpdateOrder, RawError]:
        """Update an existing ecommerce order/cart resource.

        Args:
            id_: The ID of the order to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ecomOrders/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EcomOrdersRequestUpdateOrder | EcomOrdersRequestUpdateOrderDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[EcomOrdersResponseUpdateOrder],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

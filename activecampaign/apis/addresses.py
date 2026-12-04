from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_an_address_error import CreateAnAddressErrorBody, create_an_address_error_mapper
from ..errors.delete_an_address_error import DeleteAnAddressErrorBody, delete_an_address_error_mapper
from ..errors.delete_an_addressgroup_error import DeleteAnAddressgroupErrorBody, delete_an_addressgroup_error_mapper
from ..errors.delete_an_addresslist_error import DeleteAnAddresslistErrorBody, delete_an_addresslist_error_mapper
from ..errors.list_all_addresses_error import ListAllAddressesErrorBody, list_all_addresses_error_mapper
from ..errors.retrieve_an_address_error import RetrieveAnAddressErrorBody, retrieve_an_address_error_mapper
from ..errors.update_an_address_error import UpdateAnAddressErrorBody, update_an_address_error_mapper
from ..models.addresses_request import AddressesRequest, AddressesRequestDict
from ..models.addresses_response import AddressesResponse
from ..models.addresses_response_list_all_addresses import AddressesResponseListAllAddresses
from ..models.addresses_response_retrieve_an_address import AddressesResponseRetrieveAnAddress
from ..models.addresses_response_update_an_address import AddressesResponseUpdateAnAddress
from ..server.server import Server


class Addresses:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AddressesWithRawResponse(client, server, auth)

    def create_an_address(
        self,
        *,
        body: AddressesRequest | AddressesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AddressesResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.create_an_address(body=body, request_options=request_options))

    def delete_an_address(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the Address to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Addresses404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_an_address(id_, request_options=request_options))

    def delete_an_addressgroup(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the AddressGroup to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AddressGroups404ErrorDeleteAnAddressgroup | RawError``."""
        return unwrap(self._with_raw_response.delete_an_addressgroup(id_, request_options=request_options))

    def delete_an_addresslist(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the AddressList to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AddressLists404ErrorDeleteAnAddresslist | RawError``."""
        return unwrap(self._with_raw_response.delete_an_addresslist(id_, request_options=request_options))

    def list_all_addresses(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AddressesResponseListAllAddresses:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.list_all_addresses(request_options=request_options))

    def retrieve_an_address(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> AddressesResponseRetrieveAnAddress:
        """Send a ``GET`` request.

        Args:
            id_: ID of the Address to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.retrieve_an_address(id_, request_options=request_options))

    def update_an_address(
        self,
        id_: int,
        *,
        body: AddressesRequest | AddressesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AddressesResponseUpdateAnAddress:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the Address being changed
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Addresses404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.update_an_address(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AddressesWithRawResponse:
        return self._with_raw_response


class AsyncAddresses:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAddressesWithRawResponse(client, server, auth)

    async def create_an_address(
        self,
        *,
        body: AddressesRequest | AddressesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AddressesResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.create_an_address(body=body, request_options=request_options))

    async def delete_an_address(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the Address to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Addresses404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_an_address(id_, request_options=request_options))

    async def delete_an_addressgroup(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the AddressGroup to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AddressGroups404ErrorDeleteAnAddressgroup | RawError``."""
        return unwrap(await self._with_raw_response.delete_an_addressgroup(id_, request_options=request_options))

    async def delete_an_addresslist(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the AddressList to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AddressLists404ErrorDeleteAnAddresslist | RawError``."""
        return unwrap(await self._with_raw_response.delete_an_addresslist(id_, request_options=request_options))

    async def list_all_addresses(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AddressesResponseListAllAddresses:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.list_all_addresses(request_options=request_options))

    async def retrieve_an_address(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AddressesResponseRetrieveAnAddress:
        """Send a ``GET`` request.

        Args:
            id_: ID of the Address to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_an_address(id_, request_options=request_options))

    async def update_an_address(
        self,
        id_: int,
        *,
        body: AddressesRequest | AddressesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AddressesResponseUpdateAnAddress:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the Address being changed
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Addresses404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.update_an_address(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAddressesWithRawResponse:
        return self._with_raw_response


class AddressesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_an_address(
        self,
        *,
        body: AddressesRequest | AddressesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AddressesResponse, CreateAnAddressErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/addresses"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AddressesRequest | AddressesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AddressesResponse],
            error_mapper=create_an_address_error_mapper,
            request_options=request_options,
        )

    def delete_an_address(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAnAddressErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the Address to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/addresses/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_an_address_error_mapper,
            request_options=request_options,
        )

    def delete_an_addressgroup(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAnAddressgroupErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the AddressGroup to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/addressGroups/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_an_addressgroup_error_mapper,
            request_options=request_options,
        )

    def delete_an_addresslist(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAnAddresslistErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the AddressList to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/addressLists/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_an_addresslist_error_mapper,
            request_options=request_options,
        )

    def list_all_addresses(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AddressesResponseListAllAddresses, ListAllAddressesErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/addresses"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AddressesResponseListAllAddresses],
            error_mapper=list_all_addresses_error_mapper,
            request_options=request_options,
        )

    def retrieve_an_address(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AddressesResponseRetrieveAnAddress, RetrieveAnAddressErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the Address to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/addresses/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AddressesResponseRetrieveAnAddress],
            error_mapper=retrieve_an_address_error_mapper,
            request_options=request_options,
        )

    def update_an_address(
        self,
        id_: int,
        *,
        body: AddressesRequest | AddressesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AddressesResponseUpdateAnAddress, UpdateAnAddressErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the Address being changed
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/addresses/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AddressesRequest | AddressesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AddressesResponseUpdateAnAddress],
            error_mapper=update_an_address_error_mapper,
            request_options=request_options,
        )


class AsyncAddressesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_an_address(
        self,
        *,
        body: AddressesRequest | AddressesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AddressesResponse, CreateAnAddressErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/addresses"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AddressesRequest | AddressesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AddressesResponse],
            error_mapper=create_an_address_error_mapper,
            request_options=request_options,
        )

    async def delete_an_address(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAnAddressErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the Address to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/addresses/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_an_address_error_mapper,
            request_options=request_options,
        )

    async def delete_an_addressgroup(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAnAddressgroupErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the AddressGroup to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/addressGroups/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_an_addressgroup_error_mapper,
            request_options=request_options,
        )

    async def delete_an_addresslist(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAnAddresslistErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the AddressList to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/addressLists/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_an_addresslist_error_mapper,
            request_options=request_options,
        )

    async def list_all_addresses(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AddressesResponseListAllAddresses, ListAllAddressesErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/addresses"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AddressesResponseListAllAddresses],
            error_mapper=list_all_addresses_error_mapper,
            request_options=request_options,
        )

    async def retrieve_an_address(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AddressesResponseRetrieveAnAddress, RetrieveAnAddressErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the Address to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/addresses/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AddressesResponseRetrieveAnAddress],
            error_mapper=retrieve_an_address_error_mapper,
            request_options=request_options,
        )

    async def update_an_address(
        self,
        id_: int,
        *,
        body: AddressesRequest | AddressesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AddressesResponseUpdateAnAddress, UpdateAnAddressErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the Address being changed
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/addresses/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AddressesRequest | AddressesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AddressesResponseUpdateAnAddress],
            error_mapper=update_an_address_error_mapper,
            request_options=request_options,
        )

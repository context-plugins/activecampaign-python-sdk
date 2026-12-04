from __future__ import annotations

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
from ..errors.create_broadcast_error import CreateBroadcastErrorBody, create_broadcast_error_mapper
from ..errors.delete_broadcast_error import DeleteBroadcastErrorBody, delete_broadcast_error_mapper
from ..errors.get_broadcast_error import GetBroadcastErrorBody, get_broadcast_error_mapper
from ..errors.list_broadcasts_error import ListBroadcastsErrorBody, list_broadcasts_error_mapper
from ..errors.update_broadcast_error import UpdateBroadcastErrorBody, update_broadcast_error_mapper
from ..models.broadcast_create_request import BroadcastCreateRequest, BroadcastCreateRequestDict
from ..models.broadcast_list_response import BroadcastListResponse
from ..models.broadcast_lists_response import BroadcastListsResponse
from ..models.broadcast_message import BroadcastMessage
from ..models.broadcast_update_request import BroadcastUpdateRequest, BroadcastUpdateRequestDict
from ..models.enums.filters_status import FiltersStatusOrStr
from ..models.enums.orders_field import OrdersFieldOrStr
from ..server.server import Server


class Broadcasts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BroadcastsWithRawResponse(client, server, auth)

    def create_broadcast(
        self,
        body: BroadcastCreateRequest | BroadcastCreateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BroadcastMessage:
        """Creates a new SMS broadcast message

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Broadcast created successfully

        Raises:
            ApiError: Invalid request data Insufficient permissions ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_broadcast(body, request_options=request_options))

    def delete_broadcast(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> BroadcastMessage:
        """Performs a soft-delete on the requested message

        Args:
            id_: Broadcast ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Broadcast deleted successfully

        Raises:
            ApiError: Insufficient permissions Broadcast not found ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_broadcast(id_, request_options=request_options))

    def get_broadcast(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> BroadcastMessage:
        """Retrieves the full details for one broadcast message

        Args:
            id_: Broadcast ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Insufficient permissions Broadcast not found ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_broadcast(id_, request_options=request_options))

    def list_broadcast_lists(
        self,
        *,
        offset: int | None = 0,
        limit: int | None = 20,
        filters_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BroadcastListsResponse:
        """Gets a paged list of all broadcast lists (SMS channel)

        Args:
            offset: Offset for pagination
            limit: Number of items to return
            filters_name: Filter by list name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_broadcast_lists(
                offset=offset, limit=limit, filters_name=filters_name, request_options=request_options
            ),
        )

    def list_broadcasts(
        self,
        *,
        offset: int | None = 0,
        limit: int | None = 20,
        filters_name: str | None = None,
        filters_status: FiltersStatusOrStr | None = None,
        filters_type: str | None = None,
        orders_field: OrdersFieldOrStr | None = None,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BroadcastListResponse:
        """Gets a paged list of all of a customer's broadcast messages with optional filtering

        Args:
            offset: Offset for pagination
            limit: Number of items to return
            filters_name: Filter by broadcast name
            filters_status: Filter by broadcast status
            filters_type: Filter by broadcast type (future feature)
            orders_field: Order results by field (ASC or DESC)
            start_date: Filter by start date (YYYY-MM-DD)
            end_date: Filter by end date (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Insufficient permissions ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_broadcasts(
                offset=offset,
                limit=limit,
                filters_name=filters_name,
                filters_status=filters_status,
                filters_type=filters_type,
                orders_field=orders_field,
                start_date=start_date,
                end_date=end_date,
                request_options=request_options,
            ),
        )

    def update_broadcast(
        self,
        id_: int,
        body: BroadcastUpdateRequest | BroadcastUpdateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BroadcastMessage:
        """Updates an existing broadcast message

        Args:
            id_: Broadcast ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Broadcast updated successfully

        Raises:
            ApiError: Insufficient permissions Broadcast not found ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_broadcast(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> BroadcastsWithRawResponse:
        return self._with_raw_response


class AsyncBroadcasts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBroadcastsWithRawResponse(client, server, auth)

    async def create_broadcast(
        self,
        body: BroadcastCreateRequest | BroadcastCreateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BroadcastMessage:
        """Creates a new SMS broadcast message

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Broadcast created successfully

        Raises:
            ApiError: Invalid request data Insufficient permissions ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_broadcast(body, request_options=request_options))

    async def delete_broadcast(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> BroadcastMessage:
        """Performs a soft-delete on the requested message

        Args:
            id_: Broadcast ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Broadcast deleted successfully

        Raises:
            ApiError: Insufficient permissions Broadcast not found ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_broadcast(id_, request_options=request_options))

    async def get_broadcast(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> BroadcastMessage:
        """Retrieves the full details for one broadcast message

        Args:
            id_: Broadcast ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Insufficient permissions Broadcast not found ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_broadcast(id_, request_options=request_options))

    async def list_broadcast_lists(
        self,
        *,
        offset: int | None = 0,
        limit: int | None = 20,
        filters_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BroadcastListsResponse:
        """Gets a paged list of all broadcast lists (SMS channel)

        Args:
            offset: Offset for pagination
            limit: Number of items to return
            filters_name: Filter by list name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_broadcast_lists(
                offset=offset, limit=limit, filters_name=filters_name, request_options=request_options
            ),
        )

    async def list_broadcasts(
        self,
        *,
        offset: int | None = 0,
        limit: int | None = 20,
        filters_name: str | None = None,
        filters_status: FiltersStatusOrStr | None = None,
        filters_type: str | None = None,
        orders_field: OrdersFieldOrStr | None = None,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BroadcastListResponse:
        """Gets a paged list of all of a customer's broadcast messages with optional filtering

        Args:
            offset: Offset for pagination
            limit: Number of items to return
            filters_name: Filter by broadcast name
            filters_status: Filter by broadcast status
            filters_type: Filter by broadcast type (future feature)
            orders_field: Order results by field (ASC or DESC)
            start_date: Filter by start date (YYYY-MM-DD)
            end_date: Filter by end date (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Insufficient permissions ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_broadcasts(
                offset=offset,
                limit=limit,
                filters_name=filters_name,
                filters_status=filters_status,
                filters_type=filters_type,
                orders_field=orders_field,
                start_date=start_date,
                end_date=end_date,
                request_options=request_options,
            ),
        )

    async def update_broadcast(
        self,
        id_: int,
        body: BroadcastUpdateRequest | BroadcastUpdateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BroadcastMessage:
        """Updates an existing broadcast message

        Args:
            id_: Broadcast ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Broadcast updated successfully

        Raises:
            ApiError: Insufficient permissions Broadcast not found ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_broadcast(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBroadcastsWithRawResponse:
        return self._with_raw_response


class BroadcastsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_broadcast(
        self,
        body: BroadcastCreateRequest | BroadcastCreateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BroadcastMessage, CreateBroadcastErrorBody]:
        """Creates a new SMS broadcast message

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sms/broadcasts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BroadcastCreateRequest | BroadcastCreateRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[BroadcastMessage],
            error_mapper=create_broadcast_error_mapper,
            request_options=request_options,
        )

    def delete_broadcast(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[BroadcastMessage, DeleteBroadcastErrorBody]:
        """Performs a soft-delete on the requested message

        Args:
            id_: Broadcast ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/sms/broadcasts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[BroadcastMessage],
            error_mapper=delete_broadcast_error_mapper,
            request_options=request_options,
        )

    def get_broadcast(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[BroadcastMessage, GetBroadcastErrorBody]:
        """Retrieves the full details for one broadcast message

        Args:
            id_: Broadcast ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/broadcasts/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[BroadcastMessage],
            error_mapper=get_broadcast_error_mapper,
            request_options=request_options,
        )

    def list_broadcast_lists(
        self,
        *,
        offset: int | None = 0,
        limit: int | None = 20,
        filters_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BroadcastListsResponse, RawError]:
        """Gets a paged list of all broadcast lists (SMS channel)

        Args:
            offset: Offset for pagination
            limit: Number of items to return
            filters_name: Filter by list name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/lists"),
            query_params=[
                param[int | None]("offset", offset),
                param[int | None]("limit", limit),
                param[str | None]("filters[name]", filters_name),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[BroadcastListsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_broadcasts(
        self,
        *,
        offset: int | None = 0,
        limit: int | None = 20,
        filters_name: str | None = None,
        filters_status: FiltersStatusOrStr | None = None,
        filters_type: str | None = None,
        orders_field: OrdersFieldOrStr | None = None,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BroadcastListResponse, ListBroadcastsErrorBody]:
        """Gets a paged list of all of a customer's broadcast messages with optional filtering

        Args:
            offset: Offset for pagination
            limit: Number of items to return
            filters_name: Filter by broadcast name
            filters_status: Filter by broadcast status
            filters_type: Filter by broadcast type (future feature)
            orders_field: Order results by field (ASC or DESC)
            start_date: Filter by start date (YYYY-MM-DD)
            end_date: Filter by end date (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/broadcasts"),
            query_params=[
                param[int | None]("offset", offset),
                param[int | None]("limit", limit),
                param[str | None]("filters[name]", filters_name),
                param[FiltersStatusOrStr | None]("filters[status]", filters_status),
                param[str | None]("filters[type]", filters_type),
                param[OrdersFieldOrStr | None]("orders[field]", orders_field),
                param[Date | None]("start_date", start_date),
                param[Date | None]("end_date", end_date),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[BroadcastListResponse],
            error_mapper=list_broadcasts_error_mapper,
            request_options=request_options,
        )

    def update_broadcast(
        self,
        id_: int,
        body: BroadcastUpdateRequest | BroadcastUpdateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BroadcastMessage, UpdateBroadcastErrorBody]:
        """Updates an existing broadcast message

        Args:
            id_: Broadcast ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/sms/broadcasts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BroadcastUpdateRequest | BroadcastUpdateRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[BroadcastMessage],
            error_mapper=update_broadcast_error_mapper,
            request_options=request_options,
        )


class AsyncBroadcastsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_broadcast(
        self,
        body: BroadcastCreateRequest | BroadcastCreateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BroadcastMessage, CreateBroadcastErrorBody]:
        """Creates a new SMS broadcast message

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sms/broadcasts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BroadcastCreateRequest | BroadcastCreateRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[BroadcastMessage],
            error_mapper=create_broadcast_error_mapper,
            request_options=request_options,
        )

    async def delete_broadcast(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[BroadcastMessage, DeleteBroadcastErrorBody]:
        """Performs a soft-delete on the requested message

        Args:
            id_: Broadcast ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/sms/broadcasts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[BroadcastMessage],
            error_mapper=delete_broadcast_error_mapper,
            request_options=request_options,
        )

    async def get_broadcast(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[BroadcastMessage, GetBroadcastErrorBody]:
        """Retrieves the full details for one broadcast message

        Args:
            id_: Broadcast ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/broadcasts/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[BroadcastMessage],
            error_mapper=get_broadcast_error_mapper,
            request_options=request_options,
        )

    async def list_broadcast_lists(
        self,
        *,
        offset: int | None = 0,
        limit: int | None = 20,
        filters_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BroadcastListsResponse, RawError]:
        """Gets a paged list of all broadcast lists (SMS channel)

        Args:
            offset: Offset for pagination
            limit: Number of items to return
            filters_name: Filter by list name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/lists"),
            query_params=[
                param[int | None]("offset", offset),
                param[int | None]("limit", limit),
                param[str | None]("filters[name]", filters_name),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[BroadcastListsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_broadcasts(
        self,
        *,
        offset: int | None = 0,
        limit: int | None = 20,
        filters_name: str | None = None,
        filters_status: FiltersStatusOrStr | None = None,
        filters_type: str | None = None,
        orders_field: OrdersFieldOrStr | None = None,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BroadcastListResponse, ListBroadcastsErrorBody]:
        """Gets a paged list of all of a customer's broadcast messages with optional filtering

        Args:
            offset: Offset for pagination
            limit: Number of items to return
            filters_name: Filter by broadcast name
            filters_status: Filter by broadcast status
            filters_type: Filter by broadcast type (future feature)
            orders_field: Order results by field (ASC or DESC)
            start_date: Filter by start date (YYYY-MM-DD)
            end_date: Filter by end date (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/broadcasts"),
            query_params=[
                param[int | None]("offset", offset),
                param[int | None]("limit", limit),
                param[str | None]("filters[name]", filters_name),
                param[FiltersStatusOrStr | None]("filters[status]", filters_status),
                param[str | None]("filters[type]", filters_type),
                param[OrdersFieldOrStr | None]("orders[field]", orders_field),
                param[Date | None]("start_date", start_date),
                param[Date | None]("end_date", end_date),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[BroadcastListResponse],
            error_mapper=list_broadcasts_error_mapper,
            request_options=request_options,
        )

    async def update_broadcast(
        self,
        id_: int,
        body: BroadcastUpdateRequest | BroadcastUpdateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BroadcastMessage, UpdateBroadcastErrorBody]:
        """Updates an existing broadcast message

        Args:
            id_: Broadcast ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/sms/broadcasts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BroadcastUpdateRequest | BroadcastUpdateRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[BroadcastMessage],
            error_mapper=update_broadcast_error_mapper,
            request_options=request_options,
        )

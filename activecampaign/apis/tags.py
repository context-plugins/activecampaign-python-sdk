from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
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
from ..errors.delete_a_tag_error import DeleteATagErrorBody, delete_a_tag_error_mapper
from ..errors.retrieve_a_tag_error import RetrieveATagErrorBody, retrieve_a_tag_error_mapper
from ..errors.retrieve_all_tags_error import RetrieveAllTagsErrorBody, retrieve_all_tags_error_mapper
from ..models.enums.orders_search import OrdersSearchOrStr
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..models.tags_request_update_a_tag import TagsRequestUpdateATag, TagsRequestUpdateATagDict
from ..models.tags_response import TagsResponse
from ..models.tags_response_retrieve_a_tag import TagsResponseRetrieveATag
from ..models.tags_response_retrieve_all_tags import TagsResponseRetrieveAllTags
from ..server.server import Server


class Tags:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsWithRawResponse(client, server, auth)

    def create_a_new_tag(
        self, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> TagsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_a_new_tag(body=body, request_options=request_options))

    def delete_a_tag(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the tag to remove
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Tags404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_tag(id_, request_options=request_options))

    def retrieve_a_tag(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> TagsResponseRetrieveATag:
        """Send a ``GET`` request.

        Args:
            id_: ID of the tag to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Tags404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_tag(id_, request_options=request_options))

    def retrieve_all_tags(
        self,
        *,
        search: str | None = None,
        filters_search_operator: str | None = None,
        orders_search: OrdersSearchOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TagsResponseRetrieveAllTags:
        """Send a ``GET`` request.

        Args:
            search: Filter by name of tag(s); "contains" operator is assumed.
            filters_search_operator: Filters tags by tag name according to the operator specified. Operators currently
                supported: ``eq``, ``neq``, ``lt``, ``lte``, ``gt``, ``gte``, ``contains``, ``starts_with``
            orders_search: Orders filtered results by weight, ascending order, or descending order. If ``weight`` is
                used, exact matches are returned first, followed by matches starting with what was filtered by, followed
                by the rest of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.retrieve_all_tags(
                search=search,
                filters_search_operator=filters_search_operator,
                orders_search=orders_search,
                request_options=request_options,
            ),
        )

    def update_a_tag(
        self,
        id_: int,
        *,
        body: TagsRequestUpdateATag | TagsRequestUpdateATagDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TagsResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the tag to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_a_tag(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> TagsWithRawResponse:
        return self._with_raw_response


class AsyncTags:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsWithRawResponse(client, server, auth)

    async def create_a_new_tag(
        self,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TagsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_a_new_tag(body=body, request_options=request_options))

    async def delete_a_tag(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the tag to remove
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Tags404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_tag(id_, request_options=request_options))

    async def retrieve_a_tag(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TagsResponseRetrieveATag:
        """Send a ``GET`` request.

        Args:
            id_: ID of the tag to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Tags404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_tag(id_, request_options=request_options))

    async def retrieve_all_tags(
        self,
        *,
        search: str | None = None,
        filters_search_operator: str | None = None,
        orders_search: OrdersSearchOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TagsResponseRetrieveAllTags:
        """Send a ``GET`` request.

        Args:
            search: Filter by name of tag(s); "contains" operator is assumed.
            filters_search_operator: Filters tags by tag name according to the operator specified. Operators currently
                supported: ``eq``, ``neq``, ``lt``, ``lte``, ``gt``, ``gte``, ``contains``, ``starts_with``
            orders_search: Orders filtered results by weight, ascending order, or descending order. If ``weight`` is
                used, exact matches are returned first, followed by matches starting with what was filtered by, followed
                by the rest of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_all_tags(
                search=search,
                filters_search_operator=filters_search_operator,
                orders_search=orders_search,
                request_options=request_options,
            ),
        )

    async def update_a_tag(
        self,
        id_: int,
        *,
        body: TagsRequestUpdateATag | TagsRequestUpdateATagDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TagsResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the tag to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_a_tag(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTagsWithRawResponse:
        return self._with_raw_response


class TagsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_a_new_tag(
        self, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TagsResponse, RawError]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TagsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_a_tag(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteATagErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the tag to remove
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tags/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_a_tag_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_tag(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TagsResponseRetrieveATag, RetrieveATagErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the tag to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TagsResponseRetrieveATag],
            error_mapper=retrieve_a_tag_error_mapper,
            request_options=request_options,
        )

    def retrieve_all_tags(
        self,
        *,
        search: str | None = None,
        filters_search_operator: str | None = None,
        orders_search: OrdersSearchOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TagsResponseRetrieveAllTags, RetrieveAllTagsErrorBody]:
        """Send a ``GET`` request.

        Args:
            search: Filter by name of tag(s); "contains" operator is assumed.
            filters_search_operator: Filters tags by tag name according to the operator specified. Operators currently
                supported: ``eq``, ``neq``, ``lt``, ``lte``, ``gt``, ``gte``, ``contains``, ``starts_with``
            orders_search: Orders filtered results by weight, ascending order, or descending order. If ``weight`` is
                used, exact matches are returned first, followed by matches starting with what was filtered by, followed
                by the rest of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags"),
            query_params=[
                param[str | None]("search", search),
                param[str | None]("filters[search][<operator>]", filters_search_operator),
                param[OrdersSearchOrStr | None]("orders[search]", orders_search),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TagsResponseRetrieveAllTags],
            error_mapper=retrieve_all_tags_error_mapper,
            request_options=request_options,
        )

    def update_a_tag(
        self,
        id_: int,
        *,
        body: TagsRequestUpdateATag | TagsRequestUpdateATagDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TagsResponse, RawError]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the tag to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/tags/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequestUpdateATag | TagsRequestUpdateATagDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TagsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTagsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_a_new_tag(
        self,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TagsResponse, RawError]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TagsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_a_tag(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteATagErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the tag to remove
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tags/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_a_tag_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_tag(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TagsResponseRetrieveATag, RetrieveATagErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the tag to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TagsResponseRetrieveATag],
            error_mapper=retrieve_a_tag_error_mapper,
            request_options=request_options,
        )

    async def retrieve_all_tags(
        self,
        *,
        search: str | None = None,
        filters_search_operator: str | None = None,
        orders_search: OrdersSearchOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TagsResponseRetrieveAllTags, RetrieveAllTagsErrorBody]:
        """Send a ``GET`` request.

        Args:
            search: Filter by name of tag(s); "contains" operator is assumed.
            filters_search_operator: Filters tags by tag name according to the operator specified. Operators currently
                supported: ``eq``, ``neq``, ``lt``, ``lte``, ``gt``, ``gte``, ``contains``, ``starts_with``
            orders_search: Orders filtered results by weight, ascending order, or descending order. If ``weight`` is
                used, exact matches are returned first, followed by matches starting with what was filtered by, followed
                by the rest of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags"),
            query_params=[
                param[str | None]("search", search),
                param[str | None]("filters[search][<operator>]", filters_search_operator),
                param[OrdersSearchOrStr | None]("orders[search]", orders_search),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TagsResponseRetrieveAllTags],
            error_mapper=retrieve_all_tags_error_mapper,
            request_options=request_options,
        )

    async def update_a_tag(
        self,
        id_: int,
        *,
        body: TagsRequestUpdateATag | TagsRequestUpdateATagDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TagsResponse, RawError]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the tag to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/tags/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequestUpdateATag | TagsRequestUpdateATagDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TagsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

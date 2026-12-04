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
from ..errors.create_a_list_group_permission_error import (
    CreateAListGroupPermissionErrorBody,
    create_a_list_group_permission_error_mapper,
)
from ..errors.create_new_list_error import CreateNewListErrorBody, create_new_list_error_mapper
from ..errors.delete_a_list_error import DeleteAListErrorBody, delete_a_list_error_mapper
from ..errors.exclusions_retrieve_a_list_error import (
    ExclusionsRetrieveAListErrorBody,
    exclusions_retrieve_a_list_error_mapper,
)
from ..errors.exclusions_retrieve_an_exclusion_error import (
    ExclusionsRetrieveAnExclusionErrorBody,
    exclusions_retrieve_an_exclusion_error_mapper,
)
from ..errors.retrieve_a_list_error import RetrieveAListErrorBody, retrieve_a_list_error_mapper
from ..errors.retrieve_all_lists_error import RetrieveAllListsErrorBody, retrieve_all_lists_error_mapper
from ..errors.update_an_exclusion_error import UpdateAnExclusionErrorBody, update_an_exclusion_error_mapper
from ..models.enums.orders_lists import OrdersListsOrStr
from ..models.enums.orders_match_phrase import OrdersMatchPhraseOrStr
from ..models.list_groups_request import ListGroupsRequest, ListGroupsRequestDict
from ..models.list_groups_response import ListGroupsResponse
from ..models.lists_exclusions_request import ListsExclusionsRequest, ListsExclusionsRequestDict
from ..models.lists_exclusions_response import ListsExclusionsResponse
from ..models.lists_exclusions_response_exclusions_retrieve_a_list import ListsExclusionsResponseExclusionsRetrieveAList
from ..models.lists_request import ListsRequest, ListsRequestDict
from ..models.lists_response import ListsResponse
from ..models.lists_response_retrieve_a_list import ListsResponseRetrieveAList
from ..models.lists_response_retrieve_all_lists import ListsResponseRetrieveAllLists
from ..server.server import Server


class Lists:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListsWithRawResponse(client, server, auth)

    def create_a_list_group_permission(
        self,
        *,
        body: ListGroupsRequest | ListGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGroupsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 403 ``error`` is ``ListGroups403ErrorCreateAListGroupPermission | RawError``."""
        return unwrap(
            self._with_raw_response.create_a_list_group_permission(body=body, request_options=request_options)
        )

    def create_new_list(
        self,
        *,
        body: ListsRequest | ListsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 403 ``error`` is ``dict[str, Any] | Lists403ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.create_new_list(body=body, request_options=request_options))

    def delete_a_list(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the list to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Lists403ErrorDeleteAListModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_list(id_, request_options=request_options))

    def exclusions_retrieve_a_list(
        self,
        *,
        filters_match_phrase: str | None = None,
        filters_lists: list[int] | None = None,
        orders_match_phrase: OrdersMatchPhraseOrStr | None = None,
        orders_lists: OrdersListsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListsExclusionsResponseExclusionsRetrieveAList:
        """Send a ``GET`` request.

        Args:
            filters_match_phrase: Filters by the match phrase, for example ``filters[matchPhrase]=.com``
            filters_lists: Filters by the list ID, for example ``filters[lists][]=1``. You can filter by many list IDs
            orders_match_phrase: Sort by the matchPhrase
            orders_lists: Sort by lists IDs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``ListsExclusions422ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.exclusions_retrieve_a_list(
                filters_match_phrase=filters_match_phrase,
                filters_lists=filters_lists,
                orders_match_phrase=orders_match_phrase,
                orders_lists=orders_lists,
                request_options=request_options,
            ),
        )

    def exclusions_retrieve_an_exclusion(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListsExclusionsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the exclusion to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ListsExclusions404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.exclusions_retrieve_an_exclusion(id_, request_options=request_options))

    def retrieve_a_list(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListsResponseRetrieveAList:
        """Send a ``GET`` request.

        Args:
            id_: ID of the lists to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 404 ``error`` is ``Lists403ErrorModel | Lists404ErrorRetrieveAList | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_list(id_, request_options=request_options))

    def retrieve_all_lists(
        self,
        *,
        filters_name: str | None = None,
        limit: int | None = None,
        filters_name_operator: str | None = None,
        orders_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListsResponseRetrieveAllLists:
        """Send a ``GET`` request.

        Args:
            filters_name: Filter by the name of the list
            limit: Limit the number of returned results
            filters_name_operator: Filters lists by list name according to the operator specified. (See supported
                operators below)
            orders_name: Orders filtered results by weight, ascending order, or descending order. If weight is used,
                exact matches are returned first, followed by matches starting with what was filtered by, followed by
                the rest of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Lists403ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.retrieve_all_lists(
                filters_name=filters_name,
                limit=limit,
                filters_name_operator=filters_name_operator,
                orders_name=orders_name,
                request_options=request_options,
            ),
        )

    def update_an_exclusion(
        self,
        id_: int,
        *,
        body: ListsExclusionsRequest | ListsExclusionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListsExclusionsResponse:
        """Send a ``PUT`` request.

        Args:
            id_: The Exclusion's ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 404 422 ``error`` is ``ListsExclusions403ErrorUpdateAnExclusion | ListsExclusions404ErrorModel
                | ListsExclusions422ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.update_an_exclusion(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListsWithRawResponse:
        return self._with_raw_response


class AsyncLists:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListsWithRawResponse(client, server, auth)

    async def create_a_list_group_permission(
        self,
        *,
        body: ListGroupsRequest | ListGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGroupsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 403 ``error`` is ``ListGroups403ErrorCreateAListGroupPermission | RawError``."""
        return unwrap(
            await self._with_raw_response.create_a_list_group_permission(body=body, request_options=request_options)
        )

    async def create_new_list(
        self,
        *,
        body: ListsRequest | ListsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 403 ``error`` is ``dict[str, Any] | Lists403ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.create_new_list(body=body, request_options=request_options))

    async def delete_a_list(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the list to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Lists403ErrorDeleteAListModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_list(id_, request_options=request_options))

    async def exclusions_retrieve_a_list(
        self,
        *,
        filters_match_phrase: str | None = None,
        filters_lists: list[int] | None = None,
        orders_match_phrase: OrdersMatchPhraseOrStr | None = None,
        orders_lists: OrdersListsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListsExclusionsResponseExclusionsRetrieveAList:
        """Send a ``GET`` request.

        Args:
            filters_match_phrase: Filters by the match phrase, for example ``filters[matchPhrase]=.com``
            filters_lists: Filters by the list ID, for example ``filters[lists][]=1``. You can filter by many list IDs
            orders_match_phrase: Sort by the matchPhrase
            orders_lists: Sort by lists IDs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``ListsExclusions422ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.exclusions_retrieve_a_list(
                filters_match_phrase=filters_match_phrase,
                filters_lists=filters_lists,
                orders_match_phrase=orders_match_phrase,
                orders_lists=orders_lists,
                request_options=request_options,
            ),
        )

    async def exclusions_retrieve_an_exclusion(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListsExclusionsResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the exclusion to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``ListsExclusions404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.exclusions_retrieve_an_exclusion(id_, request_options=request_options)
        )

    async def retrieve_a_list(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListsResponseRetrieveAList:
        """Send a ``GET`` request.

        Args:
            id_: ID of the lists to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 404 ``error`` is ``Lists403ErrorModel | Lists404ErrorRetrieveAList | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_list(id_, request_options=request_options))

    async def retrieve_all_lists(
        self,
        *,
        filters_name: str | None = None,
        limit: int | None = None,
        filters_name_operator: str | None = None,
        orders_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListsResponseRetrieveAllLists:
        """Send a ``GET`` request.

        Args:
            filters_name: Filter by the name of the list
            limit: Limit the number of returned results
            filters_name_operator: Filters lists by list name according to the operator specified. (See supported
                operators below)
            orders_name: Orders filtered results by weight, ascending order, or descending order. If weight is used,
                exact matches are returned first, followed by matches starting with what was filtered by, followed by
                the rest of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Lists403ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_all_lists(
                filters_name=filters_name,
                limit=limit,
                filters_name_operator=filters_name_operator,
                orders_name=orders_name,
                request_options=request_options,
            ),
        )

    async def update_an_exclusion(
        self,
        id_: int,
        *,
        body: ListsExclusionsRequest | ListsExclusionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListsExclusionsResponse:
        """Send a ``PUT`` request.

        Args:
            id_: The Exclusion's ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 404 422 ``error`` is ``ListsExclusions403ErrorUpdateAnExclusion | ListsExclusions404ErrorModel
                | ListsExclusions422ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.update_an_exclusion(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncListsWithRawResponse:
        return self._with_raw_response


class ListsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_a_list_group_permission(
        self,
        *,
        body: ListGroupsRequest | ListGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupsResponse, CreateAListGroupPermissionErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/listGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListGroupsRequest | ListGroupsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ListGroupsResponse],
            error_mapper=create_a_list_group_permission_error_mapper,
            request_options=request_options,
        )

    def create_new_list(
        self,
        *,
        body: ListsRequest | ListsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListsResponse, CreateNewListErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/lists"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListsRequest | ListsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ListsResponse],
            error_mapper=create_new_list_error_mapper,
            request_options=request_options,
        )

    def delete_a_list(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAListErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the list to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/lists/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_a_list_error_mapper,
            request_options=request_options,
        )

    def exclusions_retrieve_a_list(
        self,
        *,
        filters_match_phrase: str | None = None,
        filters_lists: list[int] | None = None,
        orders_match_phrase: OrdersMatchPhraseOrStr | None = None,
        orders_lists: OrdersListsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListsExclusionsResponseExclusionsRetrieveAList, ExclusionsRetrieveAListErrorBody]:
        """Send a ``GET`` request.

        Args:
            filters_match_phrase: Filters by the match phrase, for example ``filters[matchPhrase]=.com``
            filters_lists: Filters by the list ID, for example ``filters[lists][]=1``. You can filter by many list IDs
            orders_match_phrase: Sort by the matchPhrase
            orders_lists: Sort by lists IDs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/lists/exclusions"),
            query_params=[
                param[str | None]("filters[matchPhrase]", filters_match_phrase),
                param[list[int] | None]("filters[lists]", filters_lists),
                param[OrdersMatchPhraseOrStr | None]("orders[matchPhrase]", orders_match_phrase),
                param[OrdersListsOrStr | None]("orders[lists]", orders_lists),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ListsExclusionsResponseExclusionsRetrieveAList],
            error_mapper=exclusions_retrieve_a_list_error_mapper,
            request_options=request_options,
        )

    def exclusions_retrieve_an_exclusion(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListsExclusionsResponse, ExclusionsRetrieveAnExclusionErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the exclusion to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/lists/exclusions/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ListsExclusionsResponse],
            error_mapper=exclusions_retrieve_an_exclusion_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_list(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListsResponseRetrieveAList, RetrieveAListErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the lists to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/lists/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ListsResponseRetrieveAList],
            error_mapper=retrieve_a_list_error_mapper,
            request_options=request_options,
        )

    def retrieve_all_lists(
        self,
        *,
        filters_name: str | None = None,
        limit: int | None = None,
        filters_name_operator: str | None = None,
        orders_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListsResponseRetrieveAllLists, RetrieveAllListsErrorBody]:
        """Send a ``GET`` request.

        Args:
            filters_name: Filter by the name of the list
            limit: Limit the number of returned results
            filters_name_operator: Filters lists by list name according to the operator specified. (See supported
                operators below)
            orders_name: Orders filtered results by weight, ascending order, or descending order. If weight is used,
                exact matches are returned first, followed by matches starting with what was filtered by, followed by
                the rest of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/lists"),
            query_params=[
                param[str | None]("filters[name]", filters_name),
                param[int | None]("limit", limit),
                param[str | None]("filters[name][<operator>]", filters_name_operator),
                param[str | None]("orders[name]", orders_name),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ListsResponseRetrieveAllLists],
            error_mapper=retrieve_all_lists_error_mapper,
            request_options=request_options,
        )

    def update_an_exclusion(
        self,
        id_: int,
        *,
        body: ListsExclusionsRequest | ListsExclusionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListsExclusionsResponse, UpdateAnExclusionErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The Exclusion's ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/lists/exclusions/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListsExclusionsRequest | ListsExclusionsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ListsExclusionsResponse],
            error_mapper=update_an_exclusion_error_mapper,
            request_options=request_options,
        )


class AsyncListsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_a_list_group_permission(
        self,
        *,
        body: ListGroupsRequest | ListGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupsResponse, CreateAListGroupPermissionErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/listGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListGroupsRequest | ListGroupsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ListGroupsResponse],
            error_mapper=create_a_list_group_permission_error_mapper,
            request_options=request_options,
        )

    async def create_new_list(
        self,
        *,
        body: ListsRequest | ListsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListsResponse, CreateNewListErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/lists"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListsRequest | ListsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ListsResponse],
            error_mapper=create_new_list_error_mapper,
            request_options=request_options,
        )

    async def delete_a_list(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAListErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the list to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/lists/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_a_list_error_mapper,
            request_options=request_options,
        )

    async def exclusions_retrieve_a_list(
        self,
        *,
        filters_match_phrase: str | None = None,
        filters_lists: list[int] | None = None,
        orders_match_phrase: OrdersMatchPhraseOrStr | None = None,
        orders_lists: OrdersListsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListsExclusionsResponseExclusionsRetrieveAList, ExclusionsRetrieveAListErrorBody]:
        """Send a ``GET`` request.

        Args:
            filters_match_phrase: Filters by the match phrase, for example ``filters[matchPhrase]=.com``
            filters_lists: Filters by the list ID, for example ``filters[lists][]=1``. You can filter by many list IDs
            orders_match_phrase: Sort by the matchPhrase
            orders_lists: Sort by lists IDs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/lists/exclusions"),
            query_params=[
                param[str | None]("filters[matchPhrase]", filters_match_phrase),
                param[list[int] | None]("filters[lists]", filters_lists),
                param[OrdersMatchPhraseOrStr | None]("orders[matchPhrase]", orders_match_phrase),
                param[OrdersListsOrStr | None]("orders[lists]", orders_lists),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ListsExclusionsResponseExclusionsRetrieveAList],
            error_mapper=exclusions_retrieve_a_list_error_mapper,
            request_options=request_options,
        )

    async def exclusions_retrieve_an_exclusion(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListsExclusionsResponse, ExclusionsRetrieveAnExclusionErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the exclusion to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/lists/exclusions/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ListsExclusionsResponse],
            error_mapper=exclusions_retrieve_an_exclusion_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_list(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListsResponseRetrieveAList, RetrieveAListErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the lists to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/lists/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ListsResponseRetrieveAList],
            error_mapper=retrieve_a_list_error_mapper,
            request_options=request_options,
        )

    async def retrieve_all_lists(
        self,
        *,
        filters_name: str | None = None,
        limit: int | None = None,
        filters_name_operator: str | None = None,
        orders_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListsResponseRetrieveAllLists, RetrieveAllListsErrorBody]:
        """Send a ``GET`` request.

        Args:
            filters_name: Filter by the name of the list
            limit: Limit the number of returned results
            filters_name_operator: Filters lists by list name according to the operator specified. (See supported
                operators below)
            orders_name: Orders filtered results by weight, ascending order, or descending order. If weight is used,
                exact matches are returned first, followed by matches starting with what was filtered by, followed by
                the rest of the results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/lists"),
            query_params=[
                param[str | None]("filters[name]", filters_name),
                param[int | None]("limit", limit),
                param[str | None]("filters[name][<operator>]", filters_name_operator),
                param[str | None]("orders[name]", orders_name),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ListsResponseRetrieveAllLists],
            error_mapper=retrieve_all_lists_error_mapper,
            request_options=request_options,
        )

    async def update_an_exclusion(
        self,
        id_: int,
        *,
        body: ListsExclusionsRequest | ListsExclusionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListsExclusionsResponse, UpdateAnExclusionErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The Exclusion's ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/lists/exclusions/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListsExclusionsRequest | ListsExclusionsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ListsExclusionsResponse],
            error_mapper=update_an_exclusion_error_mapper,
            request_options=request_options,
        )

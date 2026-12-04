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
from ..errors.delete_variable_error import DeleteVariableErrorBody, delete_variable_error_mapper
from ..errors.edit_variable_error import EditVariableErrorBody, edit_variable_error_mapper
from ..errors.list_variables_error import ListVariablesErrorBody, list_variables_error_mapper
from ..errors.retrieve_variable_error import RetrieveVariableErrorBody, retrieve_variable_error_mapper
from ..models.personalizations_lock_response import PersonalizationsLockResponse
from ..models.personalizations_request import PersonalizationsRequest, PersonalizationsRequestDict
from ..models.personalizations_response import PersonalizationsResponse
from ..models.personalizations_response_create_variable import PersonalizationsResponseCreateVariable
from ..models.personalizations_response_edit_variable import PersonalizationsResponseEditVariable
from ..models.personalizations_response_retrieve_variable import PersonalizationsResponseRetrieveVariable
from ..models.personalizations_unlock_response import PersonalizationsUnlockResponse
from ..server.server import Server


class Personalizations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PersonalizationsWithRawResponse(client, server, auth)

    def bulk_delete_variables(
        self, *, ids: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Bulk delete personalization variables

        Args:
            ids: List of variables to be deleted, ie: 1,2,3
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.bulk_delete_variables(ids=ids, request_options=request_options))

    def create_variable(
        self,
        *,
        body: PersonalizationsRequest | PersonalizationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PersonalizationsResponseCreateVariable:
        """Create a personalization variable

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_variable(body=body, request_options=request_options))

    def delete_variable(
        self, variable_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete a personalization variable

        Args:
            variable_id: ID (int) of personalization/variable
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Personalizations400ErrorDeleteVariable | RawError``."""
        return unwrap(self._with_raw_response.delete_variable(variable_id, request_options=request_options))

    def edit_variable(
        self,
        variable_id: int,
        *,
        body: PersonalizationsRequest | PersonalizationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PersonalizationsResponseEditVariable:
        """Edit a personalization variable

        Args:
            variable_id: ID (int) of personalization/variable
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Personalizations404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.edit_variable(variable_id, body=body, request_options=request_options))

    def get_personalization_id_lock(
        self, variable_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> PersonalizationsLockResponse:
        """Send a ``PATCH`` request.

        Args:
            variable_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``PersonalizationsLockResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_personalization_id_lock(variable_id, request_options=request_options))

    def list_variables(
        self,
        *,
        orders_format: str | None = None,
        orders_tag: str | None = None,
        orders_name: str | None = None,
        orders_content: str | None = None,
        filter_name: str | None = None,
        filter_tag: str | None = None,
        filter_list_name: str | None = None,
        filter_content: str | None = None,
        filter_format: str | None = None,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PersonalizationsResponse:
        """Retrieve a list of personalization variables

        Args:
            orders_format: Order variables by format (ASC/DESC)
            orders_tag: Order variables by tag (ASC/DESC)
            orders_name: Order variables by name (ASC/DESC)
            orders_content: Order variables by content (ASC/DESC)
            filter_name: Filter by variable name
            filter_tag: Filter by variable tag
            filter_list_name: Filter by name of list
            filter_content: Contents of variable
            filter_format: Filter by tag format (html, text)
            limit: Result limit (Default: 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_variables(
                orders_format=orders_format,
                orders_tag=orders_tag,
                orders_name=orders_name,
                orders_content=orders_content,
                filter_name=filter_name,
                filter_tag=filter_tag,
                filter_list_name=filter_list_name,
                filter_content=filter_content,
                filter_format=filter_format,
                limit=limit,
                request_options=request_options,
            ),
        )

    def patch_new_endpoint(
        self, variable_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> PersonalizationsUnlockResponse:
        """Send a ``PATCH`` request.

        Args:
            variable_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``PersonalizationsUnlockResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.patch_new_endpoint(variable_id, request_options=request_options))

    def retrieve_variable(
        self, variable_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> PersonalizationsResponseRetrieveVariable:
        """Retrieve an individual personalization variable

        Args:
            variable_id: ID (int) of variable
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Personalizations404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.retrieve_variable(variable_id, request_options=request_options))

    @property
    def with_raw_response(self) -> PersonalizationsWithRawResponse:
        return self._with_raw_response


class AsyncPersonalizations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPersonalizationsWithRawResponse(client, server, auth)

    async def bulk_delete_variables(
        self, *, ids: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Bulk delete personalization variables

        Args:
            ids: List of variables to be deleted, ie: 1,2,3
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.bulk_delete_variables(ids=ids, request_options=request_options))

    async def create_variable(
        self,
        *,
        body: PersonalizationsRequest | PersonalizationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PersonalizationsResponseCreateVariable:
        """Create a personalization variable

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_variable(body=body, request_options=request_options))

    async def delete_variable(
        self, variable_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete a personalization variable

        Args:
            variable_id: ID (int) of personalization/variable
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Personalizations400ErrorDeleteVariable | RawError``."""
        return unwrap(await self._with_raw_response.delete_variable(variable_id, request_options=request_options))

    async def edit_variable(
        self,
        variable_id: int,
        *,
        body: PersonalizationsRequest | PersonalizationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PersonalizationsResponseEditVariable:
        """Edit a personalization variable

        Args:
            variable_id: ID (int) of personalization/variable
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Personalizations404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.edit_variable(variable_id, body=body, request_options=request_options)
        )

    async def get_personalization_id_lock(
        self, variable_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PersonalizationsLockResponse:
        """Send a ``PATCH`` request.

        Args:
            variable_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``PersonalizationsLockResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_personalization_id_lock(variable_id, request_options=request_options)
        )

    async def list_variables(
        self,
        *,
        orders_format: str | None = None,
        orders_tag: str | None = None,
        orders_name: str | None = None,
        orders_content: str | None = None,
        filter_name: str | None = None,
        filter_tag: str | None = None,
        filter_list_name: str | None = None,
        filter_content: str | None = None,
        filter_format: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PersonalizationsResponse:
        """Retrieve a list of personalization variables

        Args:
            orders_format: Order variables by format (ASC/DESC)
            orders_tag: Order variables by tag (ASC/DESC)
            orders_name: Order variables by name (ASC/DESC)
            orders_content: Order variables by content (ASC/DESC)
            filter_name: Filter by variable name
            filter_tag: Filter by variable tag
            filter_list_name: Filter by name of list
            filter_content: Contents of variable
            filter_format: Filter by tag format (html, text)
            limit: Result limit (Default: 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_variables(
                orders_format=orders_format,
                orders_tag=orders_tag,
                orders_name=orders_name,
                orders_content=orders_content,
                filter_name=filter_name,
                filter_tag=filter_tag,
                filter_list_name=filter_list_name,
                filter_content=filter_content,
                filter_format=filter_format,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def patch_new_endpoint(
        self, variable_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PersonalizationsUnlockResponse:
        """Send a ``PATCH`` request.

        Args:
            variable_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``PersonalizationsUnlockResponse`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.patch_new_endpoint(variable_id, request_options=request_options))

    async def retrieve_variable(
        self, variable_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PersonalizationsResponseRetrieveVariable:
        """Retrieve an individual personalization variable

        Args:
            variable_id: ID (int) of variable
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Personalizations404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_variable(variable_id, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPersonalizationsWithRawResponse:
        return self._with_raw_response


class PersonalizationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def bulk_delete_variables(
        self, *, ids: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Bulk delete personalization variables

        Args:
            ids: List of variables to be deleted, ie: 1,2,3
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/personalizations/bulkdelete"),
            query_params=[param[str | None]("ids", ids)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_variable(
        self,
        *,
        body: PersonalizationsRequest | PersonalizationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PersonalizationsResponseCreateVariable, RawError]:
        """Create a personalization variable

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/personalizations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PersonalizationsRequest | PersonalizationsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[PersonalizationsResponseCreateVariable],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_variable(
        self, variable_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteVariableErrorBody]:
        """Delete a personalization variable

        Args:
            variable_id: ID (int) of personalization/variable
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/personalizations/{variableID}"),
            path_params=[param[int]("variableID", variable_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_variable_error_mapper,
            request_options=request_options,
        )

    def edit_variable(
        self,
        variable_id: int,
        *,
        body: PersonalizationsRequest | PersonalizationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PersonalizationsResponseEditVariable, EditVariableErrorBody]:
        """Edit a personalization variable

        Args:
            variable_id: ID (int) of personalization/variable
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/personalizations/{variableID}"),
            path_params=[param[int]("variableID", variable_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PersonalizationsRequest | PersonalizationsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[PersonalizationsResponseEditVariable],
            error_mapper=edit_variable_error_mapper,
            request_options=request_options,
        )

    def get_personalization_id_lock(
        self, variable_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PersonalizationsLockResponse, RawError]:
        """Send a ``PATCH`` request.

        Args:
            variable_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/personalizations/{variableID}/lock"),
            path_params=[param[str]("variableID", variable_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[PersonalizationsLockResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_variables(
        self,
        *,
        orders_format: str | None = None,
        orders_tag: str | None = None,
        orders_name: str | None = None,
        orders_content: str | None = None,
        filter_name: str | None = None,
        filter_tag: str | None = None,
        filter_list_name: str | None = None,
        filter_content: str | None = None,
        filter_format: str | None = None,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PersonalizationsResponse, ListVariablesErrorBody]:
        """Retrieve a list of personalization variables

        Args:
            orders_format: Order variables by format (ASC/DESC)
            orders_tag: Order variables by tag (ASC/DESC)
            orders_name: Order variables by name (ASC/DESC)
            orders_content: Order variables by content (ASC/DESC)
            filter_name: Filter by variable name
            filter_tag: Filter by variable tag
            filter_list_name: Filter by name of list
            filter_content: Contents of variable
            filter_format: Filter by tag format (html, text)
            limit: Result limit (Default: 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/personalizations"),
            query_params=[
                param[str | None]("orders[format]", orders_format),
                param[str | None]("orders[tag]", orders_tag),
                param[str | None]("orders[name]", orders_name),
                param[str | None]("orders[content]", orders_content),
                param[str | None]("filter[name]", filter_name),
                param[str | None]("filter[tag]", filter_tag),
                param[str | None]("filter[listName]", filter_list_name),
                param[str | None]("filter[content]", filter_content),
                param[str | None]("filter[format]", filter_format),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[PersonalizationsResponse],
            error_mapper=list_variables_error_mapper,
            request_options=request_options,
        )

    def patch_new_endpoint(
        self, variable_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PersonalizationsUnlockResponse, RawError]:
        """Send a ``PATCH`` request.

        Args:
            variable_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/personalizations/{variableID}/unlock"),
            path_params=[param[str]("variableID", variable_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[PersonalizationsUnlockResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def retrieve_variable(
        self, variable_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PersonalizationsResponseRetrieveVariable, RetrieveVariableErrorBody]:
        """Retrieve an individual personalization variable

        Args:
            variable_id: ID (int) of variable
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/personalizations/{variableID}"),
            path_params=[param[int]("variableID", variable_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[PersonalizationsResponseRetrieveVariable],
            error_mapper=retrieve_variable_error_mapper,
            request_options=request_options,
        )


class AsyncPersonalizationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def bulk_delete_variables(
        self, *, ids: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Bulk delete personalization variables

        Args:
            ids: List of variables to be deleted, ie: 1,2,3
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/personalizations/bulkdelete"),
            query_params=[param[str | None]("ids", ids)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_variable(
        self,
        *,
        body: PersonalizationsRequest | PersonalizationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PersonalizationsResponseCreateVariable, RawError]:
        """Create a personalization variable

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/personalizations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PersonalizationsRequest | PersonalizationsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[PersonalizationsResponseCreateVariable],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_variable(
        self, variable_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteVariableErrorBody]:
        """Delete a personalization variable

        Args:
            variable_id: ID (int) of personalization/variable
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/personalizations/{variableID}"),
            path_params=[param[int]("variableID", variable_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_variable_error_mapper,
            request_options=request_options,
        )

    async def edit_variable(
        self,
        variable_id: int,
        *,
        body: PersonalizationsRequest | PersonalizationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PersonalizationsResponseEditVariable, EditVariableErrorBody]:
        """Edit a personalization variable

        Args:
            variable_id: ID (int) of personalization/variable
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/personalizations/{variableID}"),
            path_params=[param[int]("variableID", variable_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PersonalizationsRequest | PersonalizationsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[PersonalizationsResponseEditVariable],
            error_mapper=edit_variable_error_mapper,
            request_options=request_options,
        )

    async def get_personalization_id_lock(
        self, variable_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PersonalizationsLockResponse, RawError]:
        """Send a ``PATCH`` request.

        Args:
            variable_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/personalizations/{variableID}/lock"),
            path_params=[param[str]("variableID", variable_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[PersonalizationsLockResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_variables(
        self,
        *,
        orders_format: str | None = None,
        orders_tag: str | None = None,
        orders_name: str | None = None,
        orders_content: str | None = None,
        filter_name: str | None = None,
        filter_tag: str | None = None,
        filter_list_name: str | None = None,
        filter_content: str | None = None,
        filter_format: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PersonalizationsResponse, ListVariablesErrorBody]:
        """Retrieve a list of personalization variables

        Args:
            orders_format: Order variables by format (ASC/DESC)
            orders_tag: Order variables by tag (ASC/DESC)
            orders_name: Order variables by name (ASC/DESC)
            orders_content: Order variables by content (ASC/DESC)
            filter_name: Filter by variable name
            filter_tag: Filter by variable tag
            filter_list_name: Filter by name of list
            filter_content: Contents of variable
            filter_format: Filter by tag format (html, text)
            limit: Result limit (Default: 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/personalizations"),
            query_params=[
                param[str | None]("orders[format]", orders_format),
                param[str | None]("orders[tag]", orders_tag),
                param[str | None]("orders[name]", orders_name),
                param[str | None]("orders[content]", orders_content),
                param[str | None]("filter[name]", filter_name),
                param[str | None]("filter[tag]", filter_tag),
                param[str | None]("filter[listName]", filter_list_name),
                param[str | None]("filter[content]", filter_content),
                param[str | None]("filter[format]", filter_format),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[PersonalizationsResponse],
            error_mapper=list_variables_error_mapper,
            request_options=request_options,
        )

    async def patch_new_endpoint(
        self, variable_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PersonalizationsUnlockResponse, RawError]:
        """Send a ``PATCH`` request.

        Args:
            variable_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/personalizations/{variableID}/unlock"),
            path_params=[param[str]("variableID", variable_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[PersonalizationsUnlockResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def retrieve_variable(
        self, variable_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PersonalizationsResponseRetrieveVariable, RetrieveVariableErrorBody]:
        """Retrieve an individual personalization variable

        Args:
            variable_id: ID (int) of variable
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/personalizations/{variableID}"),
            path_params=[param[int]("variableID", variable_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[PersonalizationsResponseRetrieveVariable],
            error_mapper=retrieve_variable_error_mapper,
            request_options=request_options,
        )

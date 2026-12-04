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
from ..errors.get_a_savedresponse_error import GetASavedresponseErrorBody, get_a_savedresponse_error_mapper
from ..errors.retrieve_a_savedresponse_error import (
    RetrieveASavedresponseErrorBody,
    retrieve_a_savedresponse_error_mapper,
)
from ..errors.saved_responses_error import SavedResponsesErrorBody, saved_responses_error_mapper
from ..errors.update_a_saved_response_error import UpdateASavedResponseErrorBody, update_a_saved_response_error_mapper
from ..models.saved_responses_request import SavedResponsesRequest, SavedResponsesRequestDict
from ..models.saved_responses_request_update_a_saved_response import (
    SavedResponsesRequestUpdateASavedResponse,
    SavedResponsesRequestUpdateASavedResponseDict,
)
from ..models.saved_responses_response import SavedResponsesResponse
from ..models.saved_responses_response_get_a_savedresponse import SavedResponsesResponseGetASavedresponse
from ..models.saved_responses_response_list_all_saved_responses import SavedResponsesResponseListAllSavedResponses
from ..models.saved_responses_response_update_a_saved_response import SavedResponsesResponseUpdateASavedResponse
from ..server.server import Server


class SavedResponses:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SavedResponsesWithRawResponse(client, server, auth)

    def get_a_savedresponse(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> SavedResponsesResponseGetASavedresponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the saved Response to recieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_a_savedresponse(id_, request_options=request_options))

    def list_all_saved_responses(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> SavedResponsesResponseListAllSavedResponses:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_all_saved_responses(request_options=request_options))

    def retrieve_a_savedresponse(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the saved response to remove
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``SavedResponses404ErrorRetrieveASavedresponse | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_savedresponse(id_, request_options=request_options))

    def saved_responses(
        self,
        *,
        body: SavedResponsesRequest | SavedResponsesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SavedResponsesResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 422 ``error`` is ``SavedResponses422ErrorSavedResponses | RawError``."""
        return unwrap(self._with_raw_response.saved_responses(body=body, request_options=request_options))

    def update_a_saved_response(
        self,
        id_: int,
        *,
        body: SavedResponsesRequestUpdateASavedResponse | SavedResponsesRequestUpdateASavedResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SavedResponsesResponseUpdateASavedResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the saved response to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``SavedResponses422ErrorUpdateASavedResponseModel | RawError``."""
        return unwrap(self._with_raw_response.update_a_saved_response(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SavedResponsesWithRawResponse:
        return self._with_raw_response


class AsyncSavedResponses:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSavedResponsesWithRawResponse(client, server, auth)

    async def get_a_savedresponse(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SavedResponsesResponseGetASavedresponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the saved Response to recieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_a_savedresponse(id_, request_options=request_options))

    async def list_all_saved_responses(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SavedResponsesResponseListAllSavedResponses:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_all_saved_responses(request_options=request_options))

    async def retrieve_a_savedresponse(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the saved response to remove
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``SavedResponses404ErrorRetrieveASavedresponse | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_savedresponse(id_, request_options=request_options))

    async def saved_responses(
        self,
        *,
        body: SavedResponsesRequest | SavedResponsesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SavedResponsesResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 422 ``error`` is ``SavedResponses422ErrorSavedResponses | RawError``."""
        return unwrap(await self._with_raw_response.saved_responses(body=body, request_options=request_options))

    async def update_a_saved_response(
        self,
        id_: int,
        *,
        body: SavedResponsesRequestUpdateASavedResponse | SavedResponsesRequestUpdateASavedResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SavedResponsesResponseUpdateASavedResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the saved response to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``SavedResponses422ErrorUpdateASavedResponseModel | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_saved_response(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSavedResponsesWithRawResponse:
        return self._with_raw_response


class SavedResponsesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_a_savedresponse(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SavedResponsesResponseGetASavedresponse, GetASavedresponseErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the saved Response to recieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/savedResponses/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[SavedResponsesResponseGetASavedresponse],
            error_mapper=get_a_savedresponse_error_mapper,
            request_options=request_options,
        )

    def list_all_saved_responses(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SavedResponsesResponseListAllSavedResponses, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/savedResponses"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[SavedResponsesResponseListAllSavedResponses],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def retrieve_a_savedresponse(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RetrieveASavedresponseErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the saved response to remove
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/savedResponses/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=retrieve_a_savedresponse_error_mapper,
            request_options=request_options,
        )

    def saved_responses(
        self,
        *,
        body: SavedResponsesRequest | SavedResponsesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SavedResponsesResponse, SavedResponsesErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/savedResponses"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SavedResponsesRequest | SavedResponsesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[SavedResponsesResponse],
            error_mapper=saved_responses_error_mapper,
            request_options=request_options,
        )

    def update_a_saved_response(
        self,
        id_: int,
        *,
        body: SavedResponsesRequestUpdateASavedResponse | SavedResponsesRequestUpdateASavedResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SavedResponsesResponseUpdateASavedResponse, UpdateASavedResponseErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the saved response to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/savedResponses/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SavedResponsesRequestUpdateASavedResponse | SavedResponsesRequestUpdateASavedResponseDict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[SavedResponsesResponseUpdateASavedResponse],
            error_mapper=update_a_saved_response_error_mapper,
            request_options=request_options,
        )


class AsyncSavedResponsesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_a_savedresponse(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SavedResponsesResponseGetASavedresponse, GetASavedresponseErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the saved Response to recieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/savedResponses/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[SavedResponsesResponseGetASavedresponse],
            error_mapper=get_a_savedresponse_error_mapper,
            request_options=request_options,
        )

    async def list_all_saved_responses(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SavedResponsesResponseListAllSavedResponses, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/savedResponses"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[SavedResponsesResponseListAllSavedResponses],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def retrieve_a_savedresponse(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RetrieveASavedresponseErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the saved response to remove
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/savedResponses/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=retrieve_a_savedresponse_error_mapper,
            request_options=request_options,
        )

    async def saved_responses(
        self,
        *,
        body: SavedResponsesRequest | SavedResponsesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SavedResponsesResponse, SavedResponsesErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/savedResponses"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SavedResponsesRequest | SavedResponsesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[SavedResponsesResponse],
            error_mapper=saved_responses_error_mapper,
            request_options=request_options,
        )

    async def update_a_saved_response(
        self,
        id_: int,
        *,
        body: SavedResponsesRequestUpdateASavedResponse | SavedResponsesRequestUpdateASavedResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SavedResponsesResponseUpdateASavedResponse, UpdateASavedResponseErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the saved response to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/savedResponses/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SavedResponsesRequestUpdateASavedResponse | SavedResponsesRequestUpdateASavedResponseDict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[SavedResponsesResponseUpdateASavedResponse],
            error_mapper=update_a_saved_response_error_mapper,
            request_options=request_options,
        )

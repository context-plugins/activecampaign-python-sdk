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
from ..errors.create_a_new_message_error import CreateANewMessageErrorBody, create_a_new_message_error_mapper
from ..errors.delete_a_message_error import DeleteAMessageErrorBody, delete_a_message_error_mapper
from ..errors.list_all_messages_error import ListAllMessagesErrorBody, list_all_messages_error_mapper
from ..errors.retrieve_a_message_error import RetrieveAMessageErrorBody, retrieve_a_message_error_mapper
from ..errors.update_a_message_error import UpdateAMessageErrorBody, update_a_message_error_mapper
from ..models.messages_request import MessagesRequest, MessagesRequestDict
from ..models.messages_request_update_a_message import MessagesRequestUpdateAMessage, MessagesRequestUpdateAMessageDict
from ..models.messages_response import MessagesResponse
from ..models.messages_response_list_all_messages import MessagesResponseListAllMessages
from ..models.messages_response_retrieve_a_message import MessagesResponseRetrieveAMessage
from ..models.messages_response_update_a_message import MessagesResponseUpdateAMessage
from ..server.server import Server


class Messages:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MessagesWithRawResponse(client, server, auth)

    def create_a_new_message(
        self,
        *,
        body: MessagesRequest | MessagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MessagesResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.create_a_new_message(body=body, request_options=request_options))

    def delete_a_message(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the message to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.delete_a_message(id_, request_options=request_options))

    def list_all_messages(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> MessagesResponseListAllMessages:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.list_all_messages(request_options=request_options))

    def retrieve_a_message(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> MessagesResponseRetrieveAMessage:
        """Send a ``GET`` request.

        Args:
            id_: ID of the message to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Messages404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_message(id_, request_options=request_options))

    def update_a_message(
        self,
        id_: str,
        *,
        body: MessagesRequestUpdateAMessage | MessagesRequestUpdateAMessageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MessagesResponseUpdateAMessage:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the message to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Messages404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.update_a_message(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MessagesWithRawResponse:
        return self._with_raw_response


class AsyncMessages:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMessagesWithRawResponse(client, server, auth)

    async def create_a_new_message(
        self,
        *,
        body: MessagesRequest | MessagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MessagesResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.create_a_new_message(body=body, request_options=request_options))

    async def delete_a_message(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the message to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_message(id_, request_options=request_options))

    async def list_all_messages(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> MessagesResponseListAllMessages:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.list_all_messages(request_options=request_options))

    async def retrieve_a_message(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> MessagesResponseRetrieveAMessage:
        """Send a ``GET`` request.

        Args:
            id_: ID of the message to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Messages404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_message(id_, request_options=request_options))

    async def update_a_message(
        self,
        id_: str,
        *,
        body: MessagesRequestUpdateAMessage | MessagesRequestUpdateAMessageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MessagesResponseUpdateAMessage:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the message to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Messages404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.update_a_message(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMessagesWithRawResponse:
        return self._with_raw_response


class MessagesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_a_new_message(
        self,
        *,
        body: MessagesRequest | MessagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MessagesResponse, CreateANewMessageErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/messages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MessagesRequest | MessagesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[MessagesResponse],
            error_mapper=create_a_new_message_error_mapper,
            request_options=request_options,
        )

    def delete_a_message(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAMessageErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the message to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/messages/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_a_message_error_mapper,
            request_options=request_options,
        )

    def list_all_messages(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[MessagesResponseListAllMessages, ListAllMessagesErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/messages"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[MessagesResponseListAllMessages],
            error_mapper=list_all_messages_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_message(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[MessagesResponseRetrieveAMessage, RetrieveAMessageErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the message to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/messages/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[MessagesResponseRetrieveAMessage],
            error_mapper=retrieve_a_message_error_mapper,
            request_options=request_options,
        )

    def update_a_message(
        self,
        id_: str,
        *,
        body: MessagesRequestUpdateAMessage | MessagesRequestUpdateAMessageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MessagesResponseUpdateAMessage, UpdateAMessageErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the message to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/messages/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MessagesRequestUpdateAMessage | MessagesRequestUpdateAMessageDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[MessagesResponseUpdateAMessage],
            error_mapper=update_a_message_error_mapper,
            request_options=request_options,
        )


class AsyncMessagesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_a_new_message(
        self,
        *,
        body: MessagesRequest | MessagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MessagesResponse, CreateANewMessageErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/messages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MessagesRequest | MessagesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[MessagesResponse],
            error_mapper=create_a_new_message_error_mapper,
            request_options=request_options,
        )

    async def delete_a_message(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAMessageErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the message to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/messages/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_a_message_error_mapper,
            request_options=request_options,
        )

    async def list_all_messages(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[MessagesResponseListAllMessages, ListAllMessagesErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/messages"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[MessagesResponseListAllMessages],
            error_mapper=list_all_messages_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_message(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[MessagesResponseRetrieveAMessage, RetrieveAMessageErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the message to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/messages/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[MessagesResponseRetrieveAMessage],
            error_mapper=retrieve_a_message_error_mapper,
            request_options=request_options,
        )

    async def update_a_message(
        self,
        id_: str,
        *,
        body: MessagesRequestUpdateAMessage | MessagesRequestUpdateAMessageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MessagesResponseUpdateAMessage, UpdateAMessageErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the message to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/messages/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MessagesRequestUpdateAMessage | MessagesRequestUpdateAMessageDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[MessagesResponseUpdateAMessage],
            error_mapper=update_a_message_error_mapper,
            request_options=request_options,
        )

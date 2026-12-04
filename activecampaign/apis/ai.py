from __future__ import annotations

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
from ..models.ai_broadcast_request import AiBroadcastRequest, AiBroadcastRequestDict
from ..models.ai_broadcast_response import AiBroadcastResponse
from ..models.ai_broadcast_status import AiBroadcastStatus
from ..models.ai_broadcast_update_request import AiBroadcastUpdateRequest, AiBroadcastUpdateRequestDict
from ..server.server import Server


class Ai:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AiWithRawResponse(client, server, auth)

    def create_ai_broadcast(
        self, body: AiBroadcastRequest | AiBroadcastRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> AiBroadcastResponse:
        """Creates a broadcast using AI based on prompt and tone

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            AI broadcast request initiated

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_ai_broadcast(body, request_options=request_options))

    def get_ai_broadcast_status(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AiBroadcastStatus:
        """Returns the current status of the AI process execution

        Args:
            id_: Request ID from AI broadcast creation
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Status retrieved successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_ai_broadcast_status(id_, request_options=request_options))

    def update_ai_broadcast(
        self,
        body: AiBroadcastUpdateRequest | AiBroadcastUpdateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AiBroadcastResponse:
        """Updates an existing broadcast using AI

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            AI broadcast update request initiated

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_ai_broadcast(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AiWithRawResponse:
        return self._with_raw_response


class AsyncAi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAiWithRawResponse(client, server, auth)

    async def create_ai_broadcast(
        self,
        body: AiBroadcastRequest | AiBroadcastRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AiBroadcastResponse:
        """Creates a broadcast using AI based on prompt and tone

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            AI broadcast request initiated

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_ai_broadcast(body, request_options=request_options))

    async def get_ai_broadcast_status(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AiBroadcastStatus:
        """Returns the current status of the AI process execution

        Args:
            id_: Request ID from AI broadcast creation
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Status retrieved successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_ai_broadcast_status(id_, request_options=request_options))

    async def update_ai_broadcast(
        self,
        body: AiBroadcastUpdateRequest | AiBroadcastUpdateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AiBroadcastResponse:
        """Updates an existing broadcast using AI

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            AI broadcast update request initiated

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_ai_broadcast(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAiWithRawResponse:
        return self._with_raw_response


class AiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ai_broadcast(
        self, body: AiBroadcastRequest | AiBroadcastRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AiBroadcastResponse, RawError]:
        """Creates a broadcast using AI based on prompt and tone

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sms/broadcasts/ai"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AiBroadcastRequest | AiBroadcastRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[AiBroadcastResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_ai_broadcast_status(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AiBroadcastStatus, RawError]:
        """Returns the current status of the AI process execution

        Args:
            id_: Request ID from AI broadcast creation
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/broadcasts/ai/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[AiBroadcastStatus],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_ai_broadcast(
        self,
        body: AiBroadcastUpdateRequest | AiBroadcastUpdateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AiBroadcastResponse, RawError]:
        """Updates an existing broadcast using AI

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/sms/broadcasts/ai"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AiBroadcastUpdateRequest | AiBroadcastUpdateRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[AiBroadcastResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncAiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_ai_broadcast(
        self,
        body: AiBroadcastRequest | AiBroadcastRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AiBroadcastResponse, RawError]:
        """Creates a broadcast using AI based on prompt and tone

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sms/broadcasts/ai"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AiBroadcastRequest | AiBroadcastRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[AiBroadcastResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_ai_broadcast_status(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AiBroadcastStatus, RawError]:
        """Returns the current status of the AI process execution

        Args:
            id_: Request ID from AI broadcast creation
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/broadcasts/ai/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[AiBroadcastStatus],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_ai_broadcast(
        self,
        body: AiBroadcastUpdateRequest | AiBroadcastUpdateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AiBroadcastResponse, RawError]:
        """Updates an existing broadcast using AI

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/sms/broadcasts/ai"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AiBroadcastUpdateRequest | AiBroadcastUpdateRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[AiBroadcastResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

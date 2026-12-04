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
from ..errors.get_a_list_of_webhooks_error import GetAListOfWebhooksErrorBody, get_a_list_of_webhooks_error_mapper
from ..errors.update_webhook_error import UpdateWebhookErrorBody, update_webhook_error_mapper
from ..models.webhook_events_response import WebhookEventsResponse
from ..models.webhooks_request import WebhooksRequest, WebhooksRequestDict
from ..models.webhooks_request_update_webhook import WebhooksRequestUpdateWebhook, WebhooksRequestUpdateWebhookDict
from ..models.webhooks_response import WebhooksResponse
from ..server.server import Server


class WebhooksApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WebhooksApiWithRawResponse(client, server, auth)

    def create_webhook(
        self,
        *,
        body: WebhooksRequest | WebhooksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhooksResponse:
        """Create a new webhook

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_webhook(body=body, request_options=request_options))

    def delete_webhook(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete an existing webhook

        Args:
            id_: The webhook id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_webhook(id_, request_options=request_options))

    def get_a_list_of_webhook_events(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> WebhookEventsResponse:
        """List all available webhook events

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_a_list_of_webhook_events(request_options=request_options))

    def get_a_list_of_webhooks(
        self,
        *,
        filters_name: str | None = None,
        filters_url: str | None = None,
        filters_listid: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """List all existing webhooks

        Args:
            filters_name: Filter by webhook name
            filters_url: Filter by webhook url
            filters_listid: Filter by webhook's associated list
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.get_a_list_of_webhooks(
                filters_name=filters_name,
                filters_url=filters_url,
                filters_listid=filters_listid,
                request_options=request_options,
            ),
        )

    def get_webhook(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> WebhooksResponse:
        """Retrieve an existing webhook

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_webhook(id_, request_options=request_options))

    def update_webhook(
        self,
        id_: int,
        *,
        body: WebhooksRequestUpdateWebhook | WebhooksRequestUpdateWebhookDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhooksResponse:
        """Update an existing webhook

        Args:
            id_: The webhook id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.update_webhook(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> WebhooksApiWithRawResponse:
        return self._with_raw_response


class AsyncWebhooksApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWebhooksApiWithRawResponse(client, server, auth)

    async def create_webhook(
        self,
        *,
        body: WebhooksRequest | WebhooksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhooksResponse:
        """Create a new webhook

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_webhook(body=body, request_options=request_options))

    async def delete_webhook(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing webhook

        Args:
            id_: The webhook id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_webhook(id_, request_options=request_options))

    async def get_a_list_of_webhook_events(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WebhookEventsResponse:
        """List all available webhook events

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_a_list_of_webhook_events(request_options=request_options))

    async def get_a_list_of_webhooks(
        self,
        *,
        filters_name: str | None = None,
        filters_url: str | None = None,
        filters_listid: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """List all existing webhooks

        Args:
            filters_name: Filter by webhook name
            filters_url: Filter by webhook url
            filters_listid: Filter by webhook's associated list
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.get_a_list_of_webhooks(
                filters_name=filters_name,
                filters_url=filters_url,
                filters_listid=filters_listid,
                request_options=request_options,
            ),
        )

    async def get_webhook(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WebhooksResponse:
        """Retrieve an existing webhook

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_webhook(id_, request_options=request_options))

    async def update_webhook(
        self,
        id_: int,
        *,
        body: WebhooksRequestUpdateWebhook | WebhooksRequestUpdateWebhookDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhooksResponse:
        """Update an existing webhook

        Args:
            id_: The webhook id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.update_webhook(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncWebhooksApiWithRawResponse:
        return self._with_raw_response


class WebhooksApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_webhook(
        self,
        *,
        body: WebhooksRequest | WebhooksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhooksResponse, RawError]:
        """Create a new webhook

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhooks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhooksRequest | WebhooksRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[WebhooksResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_webhook(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete an existing webhook

        Args:
            id_: The webhook id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/webhooks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_a_list_of_webhook_events(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEventsResponse, RawError]:
        """List all available webhook events

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhook/events"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[WebhookEventsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_a_list_of_webhooks(
        self,
        *,
        filters_name: str | None = None,
        filters_url: str | None = None,
        filters_listid: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, GetAListOfWebhooksErrorBody]:
        """List all existing webhooks

        Args:
            filters_name: Filter by webhook name
            filters_url: Filter by webhook url
            filters_listid: Filter by webhook's associated list
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhooks"),
            query_params=[
                param[str | None]("filters[name]", filters_name),
                param[str | None]("filters[url]", filters_url),
                param[str | None]("filters[listid]", filters_listid),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=get_a_list_of_webhooks_error_mapper,
            request_options=request_options,
        )

    def get_webhook(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WebhooksResponse, RawError]:
        """Retrieve an existing webhook

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhooks/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[WebhooksResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_webhook(
        self,
        id_: int,
        *,
        body: WebhooksRequestUpdateWebhook | WebhooksRequestUpdateWebhookDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhooksResponse, UpdateWebhookErrorBody]:
        """Update an existing webhook

        Args:
            id_: The webhook id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/webhooks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhooksRequestUpdateWebhook | WebhooksRequestUpdateWebhookDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[WebhooksResponse],
            error_mapper=update_webhook_error_mapper,
            request_options=request_options,
        )


class AsyncWebhooksApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_webhook(
        self,
        *,
        body: WebhooksRequest | WebhooksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhooksResponse, RawError]:
        """Create a new webhook

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/webhooks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhooksRequest | WebhooksRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[WebhooksResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_webhook(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete an existing webhook

        Args:
            id_: The webhook id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/webhooks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_a_list_of_webhook_events(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEventsResponse, RawError]:
        """List all available webhook events

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhook/events"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[WebhookEventsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_a_list_of_webhooks(
        self,
        *,
        filters_name: str | None = None,
        filters_url: str | None = None,
        filters_listid: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, GetAListOfWebhooksErrorBody]:
        """List all existing webhooks

        Args:
            filters_name: Filter by webhook name
            filters_url: Filter by webhook url
            filters_listid: Filter by webhook's associated list
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhooks"),
            query_params=[
                param[str | None]("filters[name]", filters_name),
                param[str | None]("filters[url]", filters_url),
                param[str | None]("filters[listid]", filters_listid),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=get_a_list_of_webhooks_error_mapper,
            request_options=request_options,
        )

    async def get_webhook(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WebhooksResponse, RawError]:
        """Retrieve an existing webhook

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/webhooks/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[WebhooksResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_webhook(
        self,
        id_: int,
        *,
        body: WebhooksRequestUpdateWebhook | WebhooksRequestUpdateWebhookDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhooksResponse, UpdateWebhookErrorBody]:
        """Update an existing webhook

        Args:
            id_: The webhook id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/webhooks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhooksRequestUpdateWebhook | WebhooksRequestUpdateWebhookDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[WebhooksResponse],
            error_mapper=update_webhook_error_mapper,
            request_options=request_options,
        )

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
from ..errors.enable_disable_event_tracking_error import (
    EnableDisableEventTrackingErrorBody,
    enable_disable_event_tracking_error_mapper,
)
from ..errors.list_all_event_types_error import ListAllEventTypesErrorBody, list_all_event_types_error_mapper
from ..errors.remove_event_name_only_error import RemoveEventNameOnlyErrorBody, remove_event_name_only_error_mapper
from ..models.event_tracking_events_request import EventTrackingEventsRequest, EventTrackingEventsRequestDict
from ..models.event_tracking_events_response import EventTrackingEventsResponse
from ..models.event_tracking_request import EventTrackingRequest, EventTrackingRequestDict
from ..server.server import Server


class EventTrackingApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventTrackingApiWithRawResponse(client, server, auth)

    def create_a_new_event_name_only(
        self,
        *,
        body: EventTrackingEventsRequest | EventTrackingEventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EventTrackingEventsResponse:
        """Create a new event tracking event (name only)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_a_new_event_name_only(body=body, request_options=request_options))

    def enable_disable_event_tracking(
        self,
        *,
        body: EventTrackingRequest | EventTrackingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Enable or disable event tracking

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.enable_disable_event_tracking(body=body, request_options=request_options))

    def list_all_event_types(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """List the names of tracked events

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.list_all_event_types(request_options=request_options))

    def remove_event_name_only(
        self, event_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Remove an existing event tracking event (name only)

        Args:
            event_name: Name of event to delete. Spaces in names are allowed, but must be encoded (for example,
                "my%20event").
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.remove_event_name_only(event_name, request_options=request_options))

    def retrieve_event_tracking_status(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Get event tracking status (enabled or disabled)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.retrieve_event_tracking_status(request_options=request_options))

    @property
    def with_raw_response(self) -> EventTrackingApiWithRawResponse:
        return self._with_raw_response


class AsyncEventTrackingApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventTrackingApiWithRawResponse(client, server, auth)

    async def create_a_new_event_name_only(
        self,
        *,
        body: EventTrackingEventsRequest | EventTrackingEventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EventTrackingEventsResponse:
        """Create a new event tracking event (name only)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_a_new_event_name_only(body=body, request_options=request_options)
        )

    async def enable_disable_event_tracking(
        self,
        *,
        body: EventTrackingRequest | EventTrackingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Enable or disable event tracking

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.enable_disable_event_tracking(body=body, request_options=request_options)
        )

    async def list_all_event_types(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """List the names of tracked events

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.list_all_event_types(request_options=request_options))

    async def remove_event_name_only(
        self, event_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Remove an existing event tracking event (name only)

        Args:
            event_name: Name of event to delete. Spaces in names are allowed, but must be encoded (for example,
                "my%20event").
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.remove_event_name_only(event_name, request_options=request_options))

    async def retrieve_event_tracking_status(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """Get event tracking status (enabled or disabled)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.retrieve_event_tracking_status(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEventTrackingApiWithRawResponse:
        return self._with_raw_response


class EventTrackingApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_a_new_event_name_only(
        self,
        *,
        body: EventTrackingEventsRequest | EventTrackingEventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EventTrackingEventsResponse, RawError]:
        """Create a new event tracking event (name only)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/eventTrackingEvents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventTrackingEventsRequest | EventTrackingEventsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[EventTrackingEventsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_disable_event_tracking(
        self,
        *,
        body: EventTrackingRequest | EventTrackingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, EnableDisableEventTrackingErrorBody]:
        """Enable or disable event tracking

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/eventTracking"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventTrackingRequest | EventTrackingRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=enable_disable_event_tracking_error_mapper,
            request_options=request_options,
        )

    def list_all_event_types(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, ListAllEventTypesErrorBody]:
        """List the names of tracked events

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/eventTrackingEvents"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=list_all_event_types_error_mapper,
            request_options=request_options,
        )

    def remove_event_name_only(
        self, event_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RemoveEventNameOnlyErrorBody]:
        """Remove an existing event tracking event (name only)

        Args:
            event_name: Name of event to delete. Spaces in names are allowed, but must be encoded (for example,
                "my%20event").
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/eventTrackingEvents/{eventName}"),
            path_params=[param[str]("eventName", event_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=remove_event_name_only_error_mapper,
            request_options=request_options,
        )

    def retrieve_event_tracking_status(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Get event tracking status (enabled or disabled)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/eventTracking"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncEventTrackingApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_a_new_event_name_only(
        self,
        *,
        body: EventTrackingEventsRequest | EventTrackingEventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EventTrackingEventsResponse, RawError]:
        """Create a new event tracking event (name only)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/eventTrackingEvents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventTrackingEventsRequest | EventTrackingEventsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[EventTrackingEventsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_disable_event_tracking(
        self,
        *,
        body: EventTrackingRequest | EventTrackingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, EnableDisableEventTrackingErrorBody]:
        """Enable or disable event tracking

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/eventTracking"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventTrackingRequest | EventTrackingRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=enable_disable_event_tracking_error_mapper,
            request_options=request_options,
        )

    async def list_all_event_types(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, ListAllEventTypesErrorBody]:
        """List the names of tracked events

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/eventTrackingEvents"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=list_all_event_types_error_mapper,
            request_options=request_options,
        )

    async def remove_event_name_only(
        self, event_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RemoveEventNameOnlyErrorBody]:
        """Remove an existing event tracking event (name only)

        Args:
            event_name: Name of event to delete. Spaces in names are allowed, but must be encoded (for example,
                "my%20event").
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/eventTrackingEvents/{eventName}"),
            path_params=[param[str]("eventName", event_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=remove_event_name_only_error_mapper,
            request_options=request_options,
        )

    async def retrieve_event_tracking_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Get event tracking status (enabled or disabled)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/eventTracking"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.track_event_error import TrackEventErrorBody, track_event_error_mapper
from ..models.event_request import EventRequest, EventRequestDict
from ..models.event_response import EventResponse
from ..server.server import Server


class Event:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = EventWithRawResponse(client, server)

    def track_event(
        self,
        *,
        body: EventRequest | EventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EventResponse:
        """Track an event using event tracking. Event Tracking must be toggled on in your ActiveCampaign account on
        "Website" -> "Site Tracking" (scroll down to Event tracking) in order for this call to work.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.track_event(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> EventWithRawResponse:
        return self._with_raw_response


class AsyncEvent:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncEventWithRawResponse(client, server)

    async def track_event(
        self,
        *,
        body: EventRequest | EventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EventResponse:
        """Track an event using event tracking. Event Tracking must be toggled on in your ActiveCampaign account on
        "Website" -> "Site Tracking" (scroll down to Event tracking) in order for this call to work.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.track_event(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEventWithRawResponse:
        return self._with_raw_response


class EventWithRawResponse(BaseRawResponse[RawClient, Server]):
    def track_event(
        self,
        *,
        body: EventRequest | EventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EventResponse, TrackEventErrorBody]:
        """Track an event using event tracking. Event Tracking must be toggled on in your ActiveCampaign account on
        "Website" -> "Site Tracking" (scroll down to Event tracking) in order for this call to work.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_trackcmp_event_api("/event"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventRequest | EventRequestDict | None](body),
            decoder=json_decoder[EventResponse],
            error_mapper=track_event_error_mapper,
            request_options=request_options,
        )


class AsyncEventWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def track_event(
        self,
        *,
        body: EventRequest | EventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EventResponse, TrackEventErrorBody]:
        """Track an event using event tracking. Event Tracking must be toggled on in your ActiveCampaign account on
        "Website" -> "Site Tracking" (scroll down to Event tracking) in order for this call to work.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_trackcmp_event_api("/event"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventRequest | EventRequestDict | None](body),
            decoder=async_json_decoder[EventResponse],
            error_mapper=track_event_error_mapper,
            request_options=request_options,
        )

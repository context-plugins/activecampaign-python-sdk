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
from ..errors.list_all_calendar_feeds1_error import (
    ListAllCalendarFeeds1ErrorBody,
    list_all_calendar_feeds1_error_mapper,
)
from ..models.calendars_request import CalendarsRequest, CalendarsRequestDict
from ..models.calendars_request_update_a_calendar_feed import (
    CalendarsRequestUpdateACalendarFeed,
    CalendarsRequestUpdateACalendarFeedDict,
)
from ..models.calendars_response import CalendarsResponse
from ..models.calendars_response_list_all_calendar_feeds import CalendarsResponseListAllCalendarFeeds
from ..models.calendars_response_list_all_calendar_feeds1 import CalendarsResponseListAllCalendarFeeds1
from ..server.server import Server


class Calendars:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CalendarsWithRawResponse(client, server, auth)

    def create_a_calendar_feed(
        self,
        *,
        body: CalendarsRequest | CalendarsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CalendarsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_a_calendar_feed(body=body, request_options=request_options))

    def list_all_calendar_feeds(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> CalendarsResponseListAllCalendarFeeds:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_all_calendar_feeds(request_options=request_options))

    def list_all_calendar_feeds_1(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> CalendarsResponseListAllCalendarFeeds1:
        """Send a ``GET`` request.

        Args:
            id_: ID of the calendar feed to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Calendars404ErrorListAllCalendarFeeds1 | RawError``."""
        return unwrap(self._with_raw_response.list_all_calendar_feeds_1(id_, request_options=request_options))

    def remove_a_calendar_feed(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the calendar feed to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_a_calendar_feed(id_, request_options=request_options))

    def update_a_calendar_feed(
        self,
        id_: int,
        *,
        body: CalendarsRequestUpdateACalendarFeed | CalendarsRequestUpdateACalendarFeedDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CalendarsResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the calendar feed to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_a_calendar_feed(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CalendarsWithRawResponse:
        return self._with_raw_response


class AsyncCalendars:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCalendarsWithRawResponse(client, server, auth)

    async def create_a_calendar_feed(
        self,
        *,
        body: CalendarsRequest | CalendarsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CalendarsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_a_calendar_feed(body=body, request_options=request_options))

    async def list_all_calendar_feeds(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CalendarsResponseListAllCalendarFeeds:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_all_calendar_feeds(request_options=request_options))

    async def list_all_calendar_feeds_1(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CalendarsResponseListAllCalendarFeeds1:
        """Send a ``GET`` request.

        Args:
            id_: ID of the calendar feed to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Calendars404ErrorListAllCalendarFeeds1 | RawError``."""
        return unwrap(await self._with_raw_response.list_all_calendar_feeds_1(id_, request_options=request_options))

    async def remove_a_calendar_feed(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the calendar feed to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.remove_a_calendar_feed(id_, request_options=request_options))

    async def update_a_calendar_feed(
        self,
        id_: int,
        *,
        body: CalendarsRequestUpdateACalendarFeed | CalendarsRequestUpdateACalendarFeedDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CalendarsResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the calendar feed to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_calendar_feed(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCalendarsWithRawResponse:
        return self._with_raw_response


class CalendarsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_a_calendar_feed(
        self,
        *,
        body: CalendarsRequest | CalendarsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CalendarsResponse, RawError]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/calendars"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CalendarsRequest | CalendarsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CalendarsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_all_calendar_feeds(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CalendarsResponseListAllCalendarFeeds, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendars"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CalendarsResponseListAllCalendarFeeds],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_all_calendar_feeds_1(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CalendarsResponseListAllCalendarFeeds1, ListAllCalendarFeeds1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the calendar feed to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendars/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CalendarsResponseListAllCalendarFeeds1],
            error_mapper=list_all_calendar_feeds1_error_mapper,
            request_options=request_options,
        )

    def remove_a_calendar_feed(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the calendar feed to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/calendars/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_a_calendar_feed(
        self,
        id_: int,
        *,
        body: CalendarsRequestUpdateACalendarFeed | CalendarsRequestUpdateACalendarFeedDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CalendarsResponse, RawError]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the calendar feed to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/calendars/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CalendarsRequestUpdateACalendarFeed | CalendarsRequestUpdateACalendarFeedDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CalendarsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncCalendarsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_a_calendar_feed(
        self,
        *,
        body: CalendarsRequest | CalendarsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CalendarsResponse, RawError]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/calendars"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CalendarsRequest | CalendarsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CalendarsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_all_calendar_feeds(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CalendarsResponseListAllCalendarFeeds, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendars"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CalendarsResponseListAllCalendarFeeds],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_all_calendar_feeds_1(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CalendarsResponseListAllCalendarFeeds1, ListAllCalendarFeeds1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the calendar feed to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendars/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CalendarsResponseListAllCalendarFeeds1],
            error_mapper=list_all_calendar_feeds1_error_mapper,
            request_options=request_options,
        )

    async def remove_a_calendar_feed(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the calendar feed to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/calendars/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_a_calendar_feed(
        self,
        id_: int,
        *,
        body: CalendarsRequestUpdateACalendarFeed | CalendarsRequestUpdateACalendarFeedDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CalendarsResponse, RawError]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the calendar feed to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/calendars/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CalendarsRequestUpdateACalendarFeed | CalendarsRequestUpdateACalendarFeedDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CalendarsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

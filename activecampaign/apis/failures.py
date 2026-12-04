from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.failure_details_response import FailureDetailsResponse
from ..server.server import Server


class Failures:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FailuresWithRawResponse(client, server, auth)

    def get_broadcast_failures(
        self,
        broadcast_id: int,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FailureDetailsResponse:
        """Returns grouping and counts of failures for the broadcast

        Args:
            broadcast_id: Broadcast ID
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Failure details retrieved successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_broadcast_failures(
                broadcast_id, start_date=start_date, end_date=end_date, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> FailuresWithRawResponse:
        return self._with_raw_response


class AsyncFailures:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFailuresWithRawResponse(client, server, auth)

    async def get_broadcast_failures(
        self,
        broadcast_id: int,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FailureDetailsResponse:
        """Returns grouping and counts of failures for the broadcast

        Args:
            broadcast_id: Broadcast ID
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Failure details retrieved successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_broadcast_failures(
                broadcast_id, start_date=start_date, end_date=end_date, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFailuresWithRawResponse:
        return self._with_raw_response


class FailuresWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_broadcast_failures(
        self,
        broadcast_id: int,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FailureDetailsResponse, RawError]:
        """Returns grouping and counts of failures for the broadcast

        Args:
            broadcast_id: Broadcast ID
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/broadcasts/metrics/{broadcastId}/failures"),
            path_params=[param[int]("broadcastId", broadcast_id)],
            query_params=[param[Date | None]("start_date", start_date), param[Date | None]("end_date", end_date)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[FailureDetailsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncFailuresWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_broadcast_failures(
        self,
        broadcast_id: int,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FailureDetailsResponse, RawError]:
        """Returns grouping and counts of failures for the broadcast

        Args:
            broadcast_id: Broadcast ID
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/broadcasts/metrics/{broadcastId}/failures"),
            path_params=[param[int]("broadcastId", broadcast_id)],
            query_params=[param[Date | None]("start_date", start_date), param[Date | None]("end_date", end_date)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[FailureDetailsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

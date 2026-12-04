from __future__ import annotations

from uuid import UUID, uuid4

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
    async_text_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    text_decoder,
    unwrap,
)
from ..models.broadcast_metrics_response import BroadcastMetricsResponse
from ..models.sms_broadcasts_export_request import SmsBroadcastsExportRequest, SmsBroadcastsExportRequestDict
from ..models.sms_broadcasts_metrics_request import SmsBroadcastsMetricsRequest, SmsBroadcastsMetricsRequestDict
from ..models.sms_broadcasts_metrics_snapshot_request import (
    SmsBroadcastsMetricsSnapshotRequest,
    SmsBroadcastsMetricsSnapshotRequestDict,
)
from ..models.snapshot_response import SnapshotResponse
from ..server.server import Server


class Metrics:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetricsWithRawResponse(client, server, auth)

    def export_broadcast_metrics(
        self,
        body: SmsBroadcastsExportRequest | SmsBroadcastsExportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Export broadcast performance metrics as CSV

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Export generated successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.export_broadcast_metrics(body, request_options=request_options))

    def get_broadcast_metrics(
        self,
        body: SmsBroadcastsMetricsRequest | SmsBroadcastsMetricsRequestDict,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BroadcastMetricsResponse:
        """Returns metrics for specified broadcast IDs

        Args:
            body: The request body.
            start_date: Start date for metrics (YYYY-MM-DD)
            end_date: End date for metrics (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Metrics retrieved successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_broadcast_metrics(
                body, start_date=start_date, end_date=end_date, request_options=request_options
            ),
        )

    def get_broadcast_snapshot(
        self,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SnapshotResponse:
        """Returns snapshot data for all broadcasts

        Args:
            start_date: Start date for snapshot (YYYY-MM-DD)
            end_date: End date for snapshot (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Snapshot retrieved successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_broadcast_snapshot(
                start_date=start_date, end_date=end_date, request_options=request_options
            ),
        )

    def get_broadcast_snapshot_by_ids(
        self,
        body: SmsBroadcastsMetricsSnapshotRequest | SmsBroadcastsMetricsSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SnapshotResponse:
        """Returns snapshot for specified broadcast IDs

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Snapshot retrieved successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_broadcast_snapshot_by_ids(body, request_options=request_options))

    @property
    def with_raw_response(self) -> MetricsWithRawResponse:
        return self._with_raw_response


class AsyncMetrics:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetricsWithRawResponse(client, server, auth)

    async def export_broadcast_metrics(
        self,
        body: SmsBroadcastsExportRequest | SmsBroadcastsExportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Export broadcast performance metrics as CSV

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Export generated successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.export_broadcast_metrics(body, request_options=request_options))

    async def get_broadcast_metrics(
        self,
        body: SmsBroadcastsMetricsRequest | SmsBroadcastsMetricsRequestDict,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BroadcastMetricsResponse:
        """Returns metrics for specified broadcast IDs

        Args:
            body: The request body.
            start_date: Start date for metrics (YYYY-MM-DD)
            end_date: End date for metrics (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Metrics retrieved successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_broadcast_metrics(
                body, start_date=start_date, end_date=end_date, request_options=request_options
            ),
        )

    async def get_broadcast_snapshot(
        self,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SnapshotResponse:
        """Returns snapshot data for all broadcasts

        Args:
            start_date: Start date for snapshot (YYYY-MM-DD)
            end_date: End date for snapshot (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Snapshot retrieved successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_broadcast_snapshot(
                start_date=start_date, end_date=end_date, request_options=request_options
            ),
        )

    async def get_broadcast_snapshot_by_ids(
        self,
        body: SmsBroadcastsMetricsSnapshotRequest | SmsBroadcastsMetricsSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SnapshotResponse:
        """Returns snapshot for specified broadcast IDs

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Snapshot retrieved successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_broadcast_snapshot_by_ids(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMetricsWithRawResponse:
        return self._with_raw_response


class MetricsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def export_broadcast_metrics(
        self,
        body: SmsBroadcastsExportRequest | SmsBroadcastsExportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RawError]:
        """Export broadcast performance metrics as CSV

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sms/broadcasts/export"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SmsBroadcastsExportRequest | SmsBroadcastsExportRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=text_decoder[str],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_broadcast_metrics(
        self,
        body: SmsBroadcastsMetricsRequest | SmsBroadcastsMetricsRequestDict,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BroadcastMetricsResponse, RawError]:
        """Returns metrics for specified broadcast IDs

        Args:
            body: The request body.
            start_date: Start date for metrics (YYYY-MM-DD)
            end_date: End date for metrics (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sms/broadcasts/metrics"),
            query_params=[param[Date | None]("start_date", start_date), param[Date | None]("end_date", end_date)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SmsBroadcastsMetricsRequest | SmsBroadcastsMetricsRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[BroadcastMetricsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_broadcast_snapshot(
        self,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SnapshotResponse, RawError]:
        """Returns snapshot data for all broadcasts

        Args:
            start_date: Start date for snapshot (YYYY-MM-DD)
            end_date: End date for snapshot (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/broadcasts/metrics/snapshot"),
            query_params=[param[Date | None]("start_date", start_date), param[Date | None]("end_date", end_date)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[SnapshotResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_broadcast_snapshot_by_ids(
        self,
        body: SmsBroadcastsMetricsSnapshotRequest | SmsBroadcastsMetricsSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SnapshotResponse, RawError]:
        """Returns snapshot for specified broadcast IDs

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sms/broadcasts/metrics/snapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SmsBroadcastsMetricsSnapshotRequest | SmsBroadcastsMetricsSnapshotRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[SnapshotResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncMetricsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def export_broadcast_metrics(
        self,
        body: SmsBroadcastsExportRequest | SmsBroadcastsExportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RawError]:
        """Export broadcast performance metrics as CSV

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sms/broadcasts/export"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SmsBroadcastsExportRequest | SmsBroadcastsExportRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=async_text_decoder[str],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_broadcast_metrics(
        self,
        body: SmsBroadcastsMetricsRequest | SmsBroadcastsMetricsRequestDict,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BroadcastMetricsResponse, RawError]:
        """Returns metrics for specified broadcast IDs

        Args:
            body: The request body.
            start_date: Start date for metrics (YYYY-MM-DD)
            end_date: End date for metrics (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sms/broadcasts/metrics"),
            query_params=[param[Date | None]("start_date", start_date), param[Date | None]("end_date", end_date)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SmsBroadcastsMetricsRequest | SmsBroadcastsMetricsRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[BroadcastMetricsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_broadcast_snapshot(
        self,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SnapshotResponse, RawError]:
        """Returns snapshot data for all broadcasts

        Args:
            start_date: Start date for snapshot (YYYY-MM-DD)
            end_date: End date for snapshot (YYYY-MM-DD)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/broadcasts/metrics/snapshot"),
            query_params=[param[Date | None]("start_date", start_date), param[Date | None]("end_date", end_date)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[SnapshotResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_broadcast_snapshot_by_ids(
        self,
        body: SmsBroadcastsMetricsSnapshotRequest | SmsBroadcastsMetricsSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SnapshotResponse, RawError]:
        """Returns snapshot for specified broadcast IDs

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sms/broadcasts/metrics/snapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SmsBroadcastsMetricsSnapshotRequest | SmsBroadcastsMetricsSnapshotRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[SnapshotResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

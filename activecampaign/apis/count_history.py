from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_count_history_by_segment_id_error import (
    GetCountHistoryBySegmentIdErrorBody,
    get_count_history_by_segment_id_error_mapper,
)
from ..errors.get_count_history_with_timestamp_error import (
    GetCountHistoryWithTimestampErrorBody,
    get_count_history_with_timestamp_error_mapper,
)
from ..models.segment_count_history_response_root_do import SegmentCountHistoryResponseRootDo
from ..server.server import Server


class CountHistory:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = CountHistoryWithRawResponse(client, server)

    def get_count_history_by_segment_id(
        self, segment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> SegmentCountHistoryResponseRootDo:
        """Up to 50 results will be returned at once. To get the next page, request again with the last result's
        timestamp formatted as an EPOCH seconds value

        Args:
            segment_id: A segment id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An array of segment count history results

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorResponseRootDo | RawError``."""
        return unwrap(
            self._with_raw_response.get_count_history_by_segment_id(segment_id, request_options=request_options)
        )

    def get_count_history_with_timestamp(
        self, segment_id: str, timestamp: float, *, request_options: RequestOptionsOrDict | None = None
    ) -> SegmentCountHistoryResponseRootDo:
        """Up to 50 results will be returned at once. To get the next page, request again with the last result's
        timestamp formatted as an EPOCH seconds value

        Args:
            segment_id: A segment id
            timestamp: Epoch seconds. Exclusive. Retrieves up to 50 segment count history records that occurred before
                this point in time
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An array of segment count history results

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorResponseRootDo | RawError``."""
        return unwrap(
            self._with_raw_response.get_count_history_with_timestamp(
                segment_id, timestamp, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CountHistoryWithRawResponse:
        return self._with_raw_response


class AsyncCountHistory:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncCountHistoryWithRawResponse(client, server)

    async def get_count_history_by_segment_id(
        self, segment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SegmentCountHistoryResponseRootDo:
        """Up to 50 results will be returned at once. To get the next page, request again with the last result's
        timestamp formatted as an EPOCH seconds value

        Args:
            segment_id: A segment id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An array of segment count history results

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorResponseRootDo | RawError``."""
        return unwrap(
            await self._with_raw_response.get_count_history_by_segment_id(segment_id, request_options=request_options)
        )

    async def get_count_history_with_timestamp(
        self, segment_id: str, timestamp: float, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SegmentCountHistoryResponseRootDo:
        """Up to 50 results will be returned at once. To get the next page, request again with the last result's
        timestamp formatted as an EPOCH seconds value

        Args:
            segment_id: A segment id
            timestamp: Epoch seconds. Exclusive. Retrieves up to 50 segment count history records that occurred before
                this point in time
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An array of segment count history results

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorResponseRootDo | RawError``."""
        return unwrap(
            await self._with_raw_response.get_count_history_with_timestamp(
                segment_id, timestamp, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCountHistoryWithRawResponse:
        return self._with_raw_response


class CountHistoryWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_count_history_by_segment_id(
        self, segment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SegmentCountHistoryResponseRootDo, GetCountHistoryBySegmentIdErrorBody]:
        """Up to 50 results will be returned at once. To get the next page, request again with the last result's
        timestamp formatted as an EPOCH seconds value

        Args:
            segment_id: A segment id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentsV2/{segmentId}/count-history"),
            path_params=[param[str]("segmentId", segment_id)],
            decoder=json_decoder[SegmentCountHistoryResponseRootDo],
            error_mapper=get_count_history_by_segment_id_error_mapper,
            request_options=request_options,
        )

    def get_count_history_with_timestamp(
        self, segment_id: str, timestamp: float, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SegmentCountHistoryResponseRootDo, GetCountHistoryWithTimestampErrorBody]:
        """Up to 50 results will be returned at once. To get the next page, request again with the last result's
        timestamp formatted as an EPOCH seconds value

        Args:
            segment_id: A segment id
            timestamp: Epoch seconds. Exclusive. Retrieves up to 50 segment count history records that occurred before
                this point in time
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_segments_count_history_api(
                "/api/3/segmentsV2/{segmentId}/count-history/{timestamp}"
            ),
            path_params=[param[str]("segmentId", segment_id), param[float]("timestamp", timestamp)],
            decoder=json_decoder[SegmentCountHistoryResponseRootDo],
            error_mapper=get_count_history_with_timestamp_error_mapper,
            request_options=request_options,
        )


class AsyncCountHistoryWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_count_history_by_segment_id(
        self, segment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SegmentCountHistoryResponseRootDo, GetCountHistoryBySegmentIdErrorBody]:
        """Up to 50 results will be returned at once. To get the next page, request again with the last result's
        timestamp formatted as an EPOCH seconds value

        Args:
            segment_id: A segment id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentsV2/{segmentId}/count-history"),
            path_params=[param[str]("segmentId", segment_id)],
            decoder=async_json_decoder[SegmentCountHistoryResponseRootDo],
            error_mapper=get_count_history_by_segment_id_error_mapper,
            request_options=request_options,
        )

    async def get_count_history_with_timestamp(
        self, segment_id: str, timestamp: float, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SegmentCountHistoryResponseRootDo, GetCountHistoryWithTimestampErrorBody]:
        """Up to 50 results will be returned at once. To get the next page, request again with the last result's
        timestamp formatted as an EPOCH seconds value

        Args:
            segment_id: A segment id
            timestamp: Epoch seconds. Exclusive. Retrieves up to 50 segment count history records that occurred before
                this point in time
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_segments_count_history_api(
                "/api/3/segmentsV2/{segmentId}/count-history/{timestamp}"
            ),
            path_params=[param[str]("segmentId", segment_id), param[float]("timestamp", timestamp)],
            decoder=async_json_decoder[SegmentCountHistoryResponseRootDo],
            error_mapper=get_count_history_with_timestamp_error_mapper,
            request_options=request_options,
        )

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
from ..errors.get_recent_count_history_error import (
    GetRecentCountHistoryErrorBody,
    get_recent_count_history_error_mapper,
)
from ..models.segment_count_history_response_root_do import SegmentCountHistoryResponseRootDo
from ..server.server import Server


class MostRecentCountHistory:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = MostRecentCountHistoryWithRawResponse(client, server)

    def get_recent_count_history(
        self, segment_ids: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> SegmentCountHistoryResponseRootDo:
        """One result per segment will be returned. Pagination not supported. Maximum 100 segmentIds per request.
        SegmentIds in the request that doesn't exist, will simply be ignored

        Args:
            segment_ids: A comma separated list of segmentId's. Example: id1,id2,id24,uuid-string,id5454
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An array of segment count history results

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorResponseRootDo | RawError``."""
        return unwrap(self._with_raw_response.get_recent_count_history(segment_ids, request_options=request_options))

    @property
    def with_raw_response(self) -> MostRecentCountHistoryWithRawResponse:
        return self._with_raw_response


class AsyncMostRecentCountHistory:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncMostRecentCountHistoryWithRawResponse(client, server)

    async def get_recent_count_history(
        self, segment_ids: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SegmentCountHistoryResponseRootDo:
        """One result per segment will be returned. Pagination not supported. Maximum 100 segmentIds per request.
        SegmentIds in the request that doesn't exist, will simply be ignored

        Args:
            segment_ids: A comma separated list of segmentId's. Example: id1,id2,id24,uuid-string,id5454
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An array of segment count history results

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorResponseRootDo | RawError``."""
        return unwrap(
            await self._with_raw_response.get_recent_count_history(segment_ids, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMostRecentCountHistoryWithRawResponse:
        return self._with_raw_response


class MostRecentCountHistoryWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_recent_count_history(
        self, segment_ids: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SegmentCountHistoryResponseRootDo, GetRecentCountHistoryErrorBody]:
        """One result per segment will be returned. Pagination not supported. Maximum 100 segmentIds per request.
        SegmentIds in the request that doesn't exist, will simply be ignored

        Args:
            segment_ids: A comma separated list of segmentId's. Example: id1,id2,id24,uuid-string,id5454
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentsV2/count-history"),
            query_params=[param[str]("segmentIds", segment_ids)],
            decoder=json_decoder[SegmentCountHistoryResponseRootDo],
            error_mapper=get_recent_count_history_error_mapper,
            request_options=request_options,
        )


class AsyncMostRecentCountHistoryWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_recent_count_history(
        self, segment_ids: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SegmentCountHistoryResponseRootDo, GetRecentCountHistoryErrorBody]:
        """One result per segment will be returned. Pagination not supported. Maximum 100 segmentIds per request.
        SegmentIds in the request that doesn't exist, will simply be ignored

        Args:
            segment_ids: A comma separated list of segmentId's. Example: id1,id2,id24,uuid-string,id5454
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentsV2/count-history"),
            query_params=[param[str]("segmentIds", segment_ids)],
            decoder=async_json_decoder[SegmentCountHistoryResponseRootDo],
            error_mapper=get_recent_count_history_error_mapper,
            request_options=request_options,
        )

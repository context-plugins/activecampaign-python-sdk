from __future__ import annotations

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
from ..errors.create_segment_error import CreateSegmentErrorBody, create_segment_error_mapper
from ..errors.delete_segment_error import DeleteSegmentErrorBody, delete_segment_error_mapper
from ..errors.get_segment_historic_error import GetSegmentHistoricErrorBody, get_segment_historic_error_mapper
from ..errors.retrieve_segment_error import RetrieveSegmentErrorBody, retrieve_segment_error_mapper
from ..errors.segment_revert_to_history_error import (
    SegmentRevertToHistoryErrorBody,
    segment_revert_to_history_error_mapper,
)
from ..errors.update_segment_error import UpdateSegmentErrorBody, update_segment_error_mapper
from ..models.root_success_do import RootSuccessDo, RootSuccessDoDict
from ..server.server import Server


class Segments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SegmentsWithRawResponse(client, server, auth)

    def create_segment(
        self, body: RootSuccessDo | RootSuccessDoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> RootSuccessDo:
        """The Segment JSON structure is extremely flexible; Only segments that are supported by the segment-builder are
        guaranteed to work as expected. Specific Condition types only support a subset of FieldDO and AggregateDO
        options. Please refer to your account's /app/segments/segment-builder page to verify what Segment JSON
        configurations are possible.

        Args:
            body: Segment Request Document Object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully saved the segment

        Raises:
            ApiError: Bad Request. See error details in response body Unauthorized Forbidden Not Found ``error`` is
                ``RootErrorDo | RawError``."""
        return unwrap(self._with_raw_response.create_segment(body, request_options=request_options))

    def delete_segment(self, segment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> RootSuccessDo:
        """Send a ``DELETE`` request.

        Args:
            segment_id: SegmentId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted the Segment. Response body is what the segment looked like prior to deletion

        Raises:
            ApiError: Unauthorized Forbidden ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_segment(segment_id, request_options=request_options))

    def get_segment_historic(
        self, segment_id: str, timestamp: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> RootSuccessDo:
        """Retrieve a Segment as it existed at the given point in time. Only segments with non-numeric SegmentIds are
        supported

        Args:
            segment_id: SegmentId
            timestamp: UTC milliseconds from the epoch
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved Segment as it existed at the given point in time

        Raises:
            ApiError: Unauthorized Forbidden Segment was Not Found at the timestamp provided ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_segment_historic(segment_id, timestamp, request_options=request_options)
        )

    def retrieve_segment(
        self, segment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> RootSuccessDo:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved most recent version of the requested segment

        Raises:
            ApiError: Unauthorized Forbidden Segment Not Found ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.retrieve_segment(segment_id, request_options=request_options))

    def segment_revert_to_history(
        self, segment_id: str, timestamp: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> RootSuccessDo:
        """Revert a segment to how it looked at a specific point in time. Only segments with non-numeric SegmentIds are
        supported

        Args:
            segment_id: SegmentId
            timestamp: UTC milliseconds from the epoch
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment successfully reverted

        Raises:
            ApiError: Bad Request. See error details in response body Unauthorized Forbidden Segment was Not Found at
                the timestamp provided ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.segment_revert_to_history(segment_id, timestamp, request_options=request_options)
        )

    def update_segment(
        self,
        segment_id: str,
        body: RootSuccessDo | RootSuccessDoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RootSuccessDo:
        """Send a ``PUT`` request.

        Args:
            segment_id: SegmentId
            body: Segment Request Document Object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully updated the Segment

        Raises:
            ApiError: Bad Request. Payload did not pass validation Unauthorized Forbidden Not Found. For a GET, DELETE,
                or PUT request, if a body is present, no segments were found. If a body is not present, the path was not
                found ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_segment(segment_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> SegmentsWithRawResponse:
        return self._with_raw_response


class AsyncSegments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSegmentsWithRawResponse(client, server, auth)

    async def create_segment(
        self, body: RootSuccessDo | RootSuccessDoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RootSuccessDo:
        """The Segment JSON structure is extremely flexible; Only segments that are supported by the segment-builder are
        guaranteed to work as expected. Specific Condition types only support a subset of FieldDO and AggregateDO
        options. Please refer to your account's /app/segments/segment-builder page to verify what Segment JSON
        configurations are possible.

        Args:
            body: Segment Request Document Object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully saved the segment

        Raises:
            ApiError: Bad Request. See error details in response body Unauthorized Forbidden Not Found ``error`` is
                ``RootErrorDo | RawError``."""
        return unwrap(await self._with_raw_response.create_segment(body, request_options=request_options))

    async def delete_segment(
        self, segment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RootSuccessDo:
        """Send a ``DELETE`` request.

        Args:
            segment_id: SegmentId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted the Segment. Response body is what the segment looked like prior to deletion

        Raises:
            ApiError: Unauthorized Forbidden ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_segment(segment_id, request_options=request_options))

    async def get_segment_historic(
        self, segment_id: str, timestamp: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RootSuccessDo:
        """Retrieve a Segment as it existed at the given point in time. Only segments with non-numeric SegmentIds are
        supported

        Args:
            segment_id: SegmentId
            timestamp: UTC milliseconds from the epoch
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved Segment as it existed at the given point in time

        Raises:
            ApiError: Unauthorized Forbidden Segment was Not Found at the timestamp provided ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_segment_historic(segment_id, timestamp, request_options=request_options)
        )

    async def retrieve_segment(
        self, segment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RootSuccessDo:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved most recent version of the requested segment

        Raises:
            ApiError: Unauthorized Forbidden Segment Not Found ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.retrieve_segment(segment_id, request_options=request_options))

    async def segment_revert_to_history(
        self, segment_id: str, timestamp: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RootSuccessDo:
        """Revert a segment to how it looked at a specific point in time. Only segments with non-numeric SegmentIds are
        supported

        Args:
            segment_id: SegmentId
            timestamp: UTC milliseconds from the epoch
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment successfully reverted

        Raises:
            ApiError: Bad Request. See error details in response body Unauthorized Forbidden Segment was Not Found at
                the timestamp provided ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.segment_revert_to_history(
                segment_id, timestamp, request_options=request_options
            ),
        )

    async def update_segment(
        self,
        segment_id: str,
        body: RootSuccessDo | RootSuccessDoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RootSuccessDo:
        """Send a ``PUT`` request.

        Args:
            segment_id: SegmentId
            body: Segment Request Document Object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully updated the Segment

        Raises:
            ApiError: Bad Request. Payload did not pass validation Unauthorized Forbidden Not Found. For a GET, DELETE,
                or PUT request, if a body is present, no segments were found. If a body is not present, the path was not
                found ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_segment(segment_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSegmentsWithRawResponse:
        return self._with_raw_response


class SegmentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_segment(
        self, body: RootSuccessDo | RootSuccessDoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RootSuccessDo, CreateSegmentErrorBody]:
        """The Segment JSON structure is extremely flexible; Only segments that are supported by the segment-builder are
        guaranteed to work as expected. Specific Condition types only support a subset of FieldDO and AggregateDO
        options. Please refer to your account's /app/segments/segment-builder page to verify what Segment JSON
        configurations are possible.

        Args:
            body: Segment Request Document Object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/segmentsV2"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RootSuccessDo | RootSuccessDoDict](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[RootSuccessDo],
            error_mapper=create_segment_error_mapper,
            request_options=request_options,
        )

    def delete_segment(
        self, segment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RootSuccessDo, DeleteSegmentErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            segment_id: SegmentId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/segmentsV2/{segmentId}"),
            path_params=[param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[RootSuccessDo],
            error_mapper=delete_segment_error_mapper,
            request_options=request_options,
        )

    def get_segment_historic(
        self, segment_id: str, timestamp: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RootSuccessDo, GetSegmentHistoricErrorBody]:
        """Retrieve a Segment as it existed at the given point in time. Only segments with non-numeric SegmentIds are
        supported

        Args:
            segment_id: SegmentId
            timestamp: UTC milliseconds from the epoch
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/segmentsV2/{segmentId}/createdDate/{timestamp}"),
            path_params=[param[str]("segmentId", segment_id), param[int]("timestamp", timestamp)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[RootSuccessDo],
            error_mapper=get_segment_historic_error_mapper,
            request_options=request_options,
        )

    def retrieve_segment(
        self, segment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RootSuccessDo, RetrieveSegmentErrorBody]:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/segmentsV2/{segmentId}"),
            path_params=[param[str]("segmentId", segment_id)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[RootSuccessDo],
            error_mapper=retrieve_segment_error_mapper,
            request_options=request_options,
        )

    def segment_revert_to_history(
        self, segment_id: str, timestamp: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RootSuccessDo, SegmentRevertToHistoryErrorBody]:
        """Revert a segment to how it looked at a specific point in time. Only segments with non-numeric SegmentIds are
        supported

        Args:
            segment_id: SegmentId
            timestamp: UTC milliseconds from the epoch
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/segmentsV2/{segmentId}/createdDate/{timestamp}"),
            path_params=[param[str]("segmentId", segment_id), param[int]("timestamp", timestamp)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[RootSuccessDo],
            error_mapper=segment_revert_to_history_error_mapper,
            request_options=request_options,
        )

    def update_segment(
        self,
        segment_id: str,
        body: RootSuccessDo | RootSuccessDoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RootSuccessDo, UpdateSegmentErrorBody]:
        """Send a ``PUT`` request.

        Args:
            segment_id: SegmentId
            body: Segment Request Document Object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/segmentsV2/{segmentId}"),
            path_params=[param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RootSuccessDo | RootSuccessDoDict](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[RootSuccessDo],
            error_mapper=update_segment_error_mapper,
            request_options=request_options,
        )


class AsyncSegmentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_segment(
        self, body: RootSuccessDo | RootSuccessDoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RootSuccessDo, CreateSegmentErrorBody]:
        """The Segment JSON structure is extremely flexible; Only segments that are supported by the segment-builder are
        guaranteed to work as expected. Specific Condition types only support a subset of FieldDO and AggregateDO
        options. Please refer to your account's /app/segments/segment-builder page to verify what Segment JSON
        configurations are possible.

        Args:
            body: Segment Request Document Object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/segmentsV2"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RootSuccessDo | RootSuccessDoDict](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[RootSuccessDo],
            error_mapper=create_segment_error_mapper,
            request_options=request_options,
        )

    async def delete_segment(
        self, segment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RootSuccessDo, DeleteSegmentErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            segment_id: SegmentId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/segmentsV2/{segmentId}"),
            path_params=[param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[RootSuccessDo],
            error_mapper=delete_segment_error_mapper,
            request_options=request_options,
        )

    async def get_segment_historic(
        self, segment_id: str, timestamp: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RootSuccessDo, GetSegmentHistoricErrorBody]:
        """Retrieve a Segment as it existed at the given point in time. Only segments with non-numeric SegmentIds are
        supported

        Args:
            segment_id: SegmentId
            timestamp: UTC milliseconds from the epoch
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/segmentsV2/{segmentId}/createdDate/{timestamp}"),
            path_params=[param[str]("segmentId", segment_id), param[int]("timestamp", timestamp)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[RootSuccessDo],
            error_mapper=get_segment_historic_error_mapper,
            request_options=request_options,
        )

    async def retrieve_segment(
        self, segment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RootSuccessDo, RetrieveSegmentErrorBody]:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/segmentsV2/{segmentId}"),
            path_params=[param[str]("segmentId", segment_id)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[RootSuccessDo],
            error_mapper=retrieve_segment_error_mapper,
            request_options=request_options,
        )

    async def segment_revert_to_history(
        self, segment_id: str, timestamp: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RootSuccessDo, SegmentRevertToHistoryErrorBody]:
        """Revert a segment to how it looked at a specific point in time. Only segments with non-numeric SegmentIds are
        supported

        Args:
            segment_id: SegmentId
            timestamp: UTC milliseconds from the epoch
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/segmentsV2/{segmentId}/createdDate/{timestamp}"),
            path_params=[param[str]("segmentId", segment_id), param[int]("timestamp", timestamp)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[RootSuccessDo],
            error_mapper=segment_revert_to_history_error_mapper,
            request_options=request_options,
        )

    async def update_segment(
        self,
        segment_id: str,
        body: RootSuccessDo | RootSuccessDoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RootSuccessDo, UpdateSegmentErrorBody]:
        """Send a ``PUT`` request.

        Args:
            segment_id: SegmentId
            body: Segment Request Document Object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/segmentsV2/{segmentId}"),
            path_params=[param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RootSuccessDo | RootSuccessDoDict](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[RootSuccessDo],
            error_mapper=update_segment_error_mapper,
            request_options=request_options,
        )

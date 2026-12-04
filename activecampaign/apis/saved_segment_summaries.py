from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_saved_segment_summaries_by_id_error import (
    GetSavedSegmentSummariesByIdErrorBody,
    get_saved_segment_summaries_by_id_error_mapper,
)
from ..errors.get_saved_segment_summaries_error import (
    GetSavedSegmentSummariesErrorBody,
    get_saved_segment_summaries_error_mapper,
)
from ..models.enums.sort_segments_saved_segment_summaries_api import (
    SortSegmentsSavedSegmentSummariesApi,
    SortSegmentsSavedSegmentSummariesApiOrStr,
)
from ..models.segment_summary_root_do_with_data import SegmentSummaryRootDoWithData
from ..server.server import Server


class SavedSegmentSummaries:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SavedSegmentSummariesWithRawResponse(client, server, auth)

    def get_saved_segment_summaries(
        self,
        *,
        page: int | None = None,
        page_size: int | None = 20,
        sort: SortSegmentsSavedSegmentSummariesApiOrStr | None = SortSegmentsSavedSegmentSummariesApi.UPDATED_DATE2,
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SegmentSummaryRootDoWithData:
        """Send a ``GET`` request.

        Args:
            page: Page Number
            page_size: Page Size
            sort: Single sort value. Dash sign indicates descending order
            search: Search for Saved Segments by name. Not case sensitive
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved Saved Segment Summaries

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment Not Found ``error`` is ``SegmentSummaryRootDo |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_saved_segment_summaries(
                page=page, page_size=page_size, sort=sort, search=search, request_options=request_options
            ),
        )

    def get_saved_segment_summaries_by_id(
        self, segment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> SegmentSummaryRootDoWithData:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieve a Saved Segment's Summary

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment Not Found ``error`` is ``SegmentSummaryRootDo |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_saved_segment_summaries_by_id(segment_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SavedSegmentSummariesWithRawResponse:
        return self._with_raw_response


class AsyncSavedSegmentSummaries:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSavedSegmentSummariesWithRawResponse(client, server, auth)

    async def get_saved_segment_summaries(
        self,
        *,
        page: int | None = None,
        page_size: int | None = 20,
        sort: SortSegmentsSavedSegmentSummariesApiOrStr | None = SortSegmentsSavedSegmentSummariesApi.UPDATED_DATE2,
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SegmentSummaryRootDoWithData:
        """Send a ``GET`` request.

        Args:
            page: Page Number
            page_size: Page Size
            sort: Single sort value. Dash sign indicates descending order
            search: Search for Saved Segments by name. Not case sensitive
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved Saved Segment Summaries

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment Not Found ``error`` is ``SegmentSummaryRootDo |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_saved_segment_summaries(
                page=page, page_size=page_size, sort=sort, search=search, request_options=request_options
            ),
        )

    async def get_saved_segment_summaries_by_id(
        self, segment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SegmentSummaryRootDoWithData:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieve a Saved Segment's Summary

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment Not Found ``error`` is ``SegmentSummaryRootDo |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_saved_segment_summaries_by_id(segment_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSavedSegmentSummariesWithRawResponse:
        return self._with_raw_response


class SavedSegmentSummariesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_saved_segment_summaries(
        self,
        *,
        page: int | None = None,
        page_size: int | None = 20,
        sort: SortSegmentsSavedSegmentSummariesApiOrStr | None = SortSegmentsSavedSegmentSummariesApi.UPDATED_DATE2,
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SegmentSummaryRootDoWithData, GetSavedSegmentSummariesErrorBody]:
        """Send a ``GET`` request.

        Args:
            page: Page Number
            page_size: Page Size
            sort: Single sort value. Dash sign indicates descending order
            search: Search for Saved Segments by name. Not case sensitive
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audiences"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[SortSegmentsSavedSegmentSummariesApiOrStr | None]("sort", sort),
                param[str | None]("search", search),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[SegmentSummaryRootDoWithData],
            error_mapper=get_saved_segment_summaries_error_mapper,
            request_options=request_options,
        )

    def get_saved_segment_summaries_by_id(
        self, segment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SegmentSummaryRootDoWithData, GetSavedSegmentSummariesByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audiences/{segmentId}"),
            path_params=[param[str]("segmentId", segment_id)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[SegmentSummaryRootDoWithData],
            error_mapper=get_saved_segment_summaries_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncSavedSegmentSummariesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_saved_segment_summaries(
        self,
        *,
        page: int | None = None,
        page_size: int | None = 20,
        sort: SortSegmentsSavedSegmentSummariesApiOrStr | None = SortSegmentsSavedSegmentSummariesApi.UPDATED_DATE2,
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SegmentSummaryRootDoWithData, GetSavedSegmentSummariesErrorBody]:
        """Send a ``GET`` request.

        Args:
            page: Page Number
            page_size: Page Size
            sort: Single sort value. Dash sign indicates descending order
            search: Search for Saved Segments by name. Not case sensitive
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audiences"),
            query_params=[
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[SortSegmentsSavedSegmentSummariesApiOrStr | None]("sort", sort),
                param[str | None]("search", search),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[SegmentSummaryRootDoWithData],
            error_mapper=get_saved_segment_summaries_error_mapper,
            request_options=request_options,
        )

    async def get_saved_segment_summaries_by_id(
        self, segment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SegmentSummaryRootDoWithData, GetSavedSegmentSummariesByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audiences/{segmentId}"),
            path_params=[param[str]("segmentId", segment_id)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[SegmentSummaryRootDoWithData],
            error_mapper=get_saved_segment_summaries_by_id_error_mapper,
            request_options=request_options,
        )

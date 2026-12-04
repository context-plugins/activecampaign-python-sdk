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
from ..errors.create_match_one_request_error import (
    CreateMatchOneRequestErrorBody,
    create_match_one_request_error_mapper,
)
from ..errors.segment_match_check_by_external_id_error import (
    SegmentMatchCheckByExternalIdErrorBody,
    segment_match_check_by_external_id_error_mapper,
)
from ..models.match_response_root_do import MatchResponseRootDo
from ..server.server import Server


class MatchOne:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MatchOneWithRawResponse(client, server, auth)

    def create_match_one_request(
        self, segment_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> MatchResponseRootDo:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            contact_id: ContactId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment and Contact evaluation completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment Not Found ``error`` is ``ErrorResponse400RootDo |
                ErrorResponse404RootDo | RawError``."""
        return unwrap(
            self._with_raw_response.create_match_one_request(segment_id, contact_id, request_options=request_options)
        )

    def segment_match_check_by_external_id(
        self,
        segment_id: str,
        contact_id: float,
        external_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MatchResponseRootDo:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            contact_id: ContactId
            external_id: externalId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment, Contact & ExternalId evaluation completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Not Found ``error`` is ``ErrorResponseRootDoSegmentsMatchOneApi
                | RawError``."""
        return unwrap(
            self._with_raw_response.segment_match_check_by_external_id(
                segment_id, contact_id, external_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MatchOneWithRawResponse:
        return self._with_raw_response


class AsyncMatchOne:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMatchOneWithRawResponse(client, server, auth)

    async def create_match_one_request(
        self, segment_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> MatchResponseRootDo:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            contact_id: ContactId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment and Contact evaluation completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment Not Found ``error`` is ``ErrorResponse400RootDo |
                ErrorResponse404RootDo | RawError``."""
        return unwrap(
            await self._with_raw_response.create_match_one_request(
                segment_id, contact_id, request_options=request_options
            ),
        )

    async def segment_match_check_by_external_id(
        self,
        segment_id: str,
        contact_id: float,
        external_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MatchResponseRootDo:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            contact_id: ContactId
            external_id: externalId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment, Contact & ExternalId evaluation completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Not Found ``error`` is ``ErrorResponseRootDoSegmentsMatchOneApi
                | RawError``."""
        return unwrap(
            await self._with_raw_response.segment_match_check_by_external_id(
                segment_id, contact_id, external_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMatchOneWithRawResponse:
        return self._with_raw_response


class MatchOneWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_match_one_request(
        self, segment_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[MatchResponseRootDo, CreateMatchOneRequestErrorBody]:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            contact_id: ContactId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/segmentMatch/{segmentId}/{contactId}"),
            path_params=[param[str]("segmentId", segment_id), param[str]("contactId", contact_id)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[MatchResponseRootDo],
            error_mapper=create_match_one_request_error_mapper,
            request_options=request_options,
        )

    def segment_match_check_by_external_id(
        self,
        segment_id: str,
        contact_id: float,
        external_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MatchResponseRootDo, SegmentMatchCheckByExternalIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            contact_id: ContactId
            external_id: externalId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/segmentMatch/{segmentId}/{contactId}/{externalId}"),
            path_params=[
                param[str]("segmentId", segment_id),
                param[float]("contactId", contact_id),
                param[str]("externalId", external_id),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[MatchResponseRootDo],
            error_mapper=segment_match_check_by_external_id_error_mapper,
            request_options=request_options,
        )


class AsyncMatchOneWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_match_one_request(
        self, segment_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[MatchResponseRootDo, CreateMatchOneRequestErrorBody]:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            contact_id: ContactId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/segmentMatch/{segmentId}/{contactId}"),
            path_params=[param[str]("segmentId", segment_id), param[str]("contactId", contact_id)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[MatchResponseRootDo],
            error_mapper=create_match_one_request_error_mapper,
            request_options=request_options,
        )

    async def segment_match_check_by_external_id(
        self,
        segment_id: str,
        contact_id: float,
        external_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MatchResponseRootDo, SegmentMatchCheckByExternalIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            segment_id: SegmentId
            contact_id: ContactId
            external_id: externalId
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/segmentMatch/{segmentId}/{contactId}/{externalId}"),
            path_params=[
                param[str]("segmentId", segment_id),
                param[float]("contactId", contact_id),
                param[str]("externalId", external_id),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[MatchResponseRootDo],
            error_mapper=segment_match_check_by_external_id_error_mapper,
            request_options=request_options,
        )

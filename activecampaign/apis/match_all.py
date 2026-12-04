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
from ..errors.create_match_all_request_error import (
    CreateMatchAllRequestErrorBody,
    create_match_all_request_error_mapper,
)
from ..errors.create_match_all_request_with_segment_id_error import (
    CreateMatchAllRequestWithSegmentIdErrorBody,
    create_match_all_request_with_segment_id_error_mapper,
)
from ..errors.find_contact_id_by_ac_playload_error import (
    FindContactIdByAcPlayloadErrorBody,
    find_contact_id_by_ac_playload_error_mapper,
)
from ..errors.get_result_set_by_id_error import GetResultSetByIdErrorBody, get_result_set_by_id_error_mapper
from ..errors.get_result_set_by_run_id_error import GetResultSetByRunIdErrorBody, get_result_set_by_run_id_error_mapper
from ..models.additional_criteria_root_do import AdditionalCriteriaRootDo, AdditionalCriteriaRootDoDict
from ..models.enums.instant import Instant, InstantOrStr
from ..models.enums.sort import Sort, SortOrStr
from ..models.match_all_response_root_do import MatchAllResponseRootDo
from ..models.root_do import RootDo, RootDoDict
from ..server.server import Server


class MatchAll:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = MatchAllWithRawResponse(client, server)

    def create_match_all_request(
        self,
        body: RootDo | RootDoDict,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        instant: InstantOrStr | None = Instant.MEMBER,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MatchAllResponseRootDo:
        """Find all Contact Id's that match the given Segment. The provided segment will be saved with a 24 hour TTL. A
        new match-all request will be initiated. If results are not ready within 4 seconds, a response that lacks a
        result-set will be returned. Use the returned segmentId and runId to poll and check back later to see if the
        result-set is ready.

        Args:
            body: The request body.
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>, field<custom-field-id>. The score<score-id> option will
                sort off of the value of a particular score. The field<custom-field-id> option will sort off of the
                value of a particular custom field.
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            instant: If present, API will return instantly with a runId without waiting for up to 4 seconds for the
                results to be ready. Useful if you want to kick off a match-all request but don't need the results
                immediately
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment match all request started and/or completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Endpoint not found ``error`` is ``ErrorResponseRootDo |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_match_all_request(
                body, sort=sort, page=page, page_size=page_size, instant=instant, request_options=request_options
            ),
        )

    def create_match_all_request_with_segment_id(
        self,
        segment_id: str,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        instant: InstantOrStr | None = Instant.MEMBER,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MatchAllResponseRootDo:
        """A new match-all request will be initiated. If results are not ready within 4 seconds, a response that lacks a
        result-set will be returned and the response's ``is_ready`` attribute will be equal to ``false``. Use the
        returned segmentId and runId to poll and check back later to see if the result-set is ready

        Args:
            segment_id: A segment id
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a
                particular score. Examples: "email", "-phone", "score2", "last_name,-first_name"
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            instant: If present, API will return instantly with a runId without waiting for up to 4 seconds for the
                results to be ready. Useful if you want to kick off a match-all request but don't need the results
                immediately
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment match all request started and/or completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment not found ``error`` is ``ErrorResponseRootDo |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_match_all_request_with_segment_id(
                segment_id, sort=sort, page=page, page_size=page_size, instant=instant, request_options=request_options
            ),
        )

    def find_contact_id_by_ac_playload(
        self,
        segment_id: str,
        body: AdditionalCriteriaRootDo | AdditionalCriteriaRootDoDict,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        instant: InstantOrStr | None = Instant.MEMBER,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MatchAllResponseRootDo:
        """Send a ``POST`` request.

        Args:
            segment_id: segmentId
            body: The request body.
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a
                particular score. Examples: "email", "-phone", "score2", "last_name,-first_name"
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            instant: If present, response will return instantly without waiting for the results to be ready
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment and contact evaluation completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment Not Found ``error`` is ``ErrorResponseRootDo |
                RawError``."""
        return unwrap(
            self._with_raw_response.find_contact_id_by_ac_playload(
                segment_id,
                body,
                sort=sort,
                page=page,
                page_size=page_size,
                instant=instant,
                request_options=request_options,
            ),
        )

    def get_result_set_by_id(
        self,
        segment_id: str,
        run_id: str,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MatchAllResponseRootDo:
        """If the result-set is not ready yet, the response's ``is_ready`` attribute will be equal to ``false``. The
        match-all request has errored out if the ``is_ready`` attribute is false and the ``run_id_end`` attribute
        contains a valid timestamp`; when this occurs please try your request again or alert the support team. If either
        the RunId or the SegmentId have expired or otherwise do not exist, a 404 with error details will be returned.

        result-sets are cached and returned in the same ``sort`` order that's requested. If the ``sort`` param is not
        provided it defaults to ``id``. You can specify a different ``sort`` order than the original request, however
        this will break the result's cache for this ``runId`` and re-kick-off a new search for results using the same
        ``runId``

        Args:
            segment_id: segmentId
            run_id: A run id
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a
                particular score. Examples: "email", "-phone", "score2", "last_name,-first_name"
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment match all request started and/or completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment or RunId not found ``error`` is ``ErrorResponseRootDo |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_result_set_by_id(
                segment_id, run_id, sort=sort, page=page, page_size=page_size, request_options=request_options
            ),
        )

    def get_result_set_by_run_id(
        self,
        segment_id: str,
        run_id: str,
        *,
        page: int | None = 1,
        page_size: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MatchAllResponseRootDo:
        """If the result-set is not ready yet, the response's ``is_ready`` attribute will be equal to ``false``. The
        match-all request has errored out if the ``is_ready`` attribute is false and the ``run_id_end`` attribute
        contains a valid timestamp`; when this occurs please try your request again or alert the support team. If either
        the RunId or the SegmentId have expired or otherwise do not exist, a 404 with error details will be returned.

        Sorting is not supported for this endpoint. This endpoint can be used to pull results from a Match All or a
        Match Some request. The original sort value will be preserved and there is no risk kicking off a new request

        Args:
            segment_id: segmentId
            run_id: A run id
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment match all request started and/or completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment or RunId not found ``error`` is ``ErrorResponseRootDo |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_result_set_by_run_id(
                segment_id, run_id, page=page, page_size=page_size, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MatchAllWithRawResponse:
        return self._with_raw_response


class AsyncMatchAll:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncMatchAllWithRawResponse(client, server)

    async def create_match_all_request(
        self,
        body: RootDo | RootDoDict,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        instant: InstantOrStr | None = Instant.MEMBER,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MatchAllResponseRootDo:
        """Find all Contact Id's that match the given Segment. The provided segment will be saved with a 24 hour TTL. A
        new match-all request will be initiated. If results are not ready within 4 seconds, a response that lacks a
        result-set will be returned. Use the returned segmentId and runId to poll and check back later to see if the
        result-set is ready.

        Args:
            body: The request body.
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>, field<custom-field-id>. The score<score-id> option will
                sort off of the value of a particular score. The field<custom-field-id> option will sort off of the
                value of a particular custom field.
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            instant: If present, API will return instantly with a runId without waiting for up to 4 seconds for the
                results to be ready. Useful if you want to kick off a match-all request but don't need the results
                immediately
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment match all request started and/or completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Endpoint not found ``error`` is ``ErrorResponseRootDo |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_match_all_request(
                body, sort=sort, page=page, page_size=page_size, instant=instant, request_options=request_options
            ),
        )

    async def create_match_all_request_with_segment_id(
        self,
        segment_id: str,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        instant: InstantOrStr | None = Instant.MEMBER,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MatchAllResponseRootDo:
        """A new match-all request will be initiated. If results are not ready within 4 seconds, a response that lacks a
        result-set will be returned and the response's ``is_ready`` attribute will be equal to ``false``. Use the
        returned segmentId and runId to poll and check back later to see if the result-set is ready

        Args:
            segment_id: A segment id
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a
                particular score. Examples: "email", "-phone", "score2", "last_name,-first_name"
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            instant: If present, API will return instantly with a runId without waiting for up to 4 seconds for the
                results to be ready. Useful if you want to kick off a match-all request but don't need the results
                immediately
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment match all request started and/or completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment not found ``error`` is ``ErrorResponseRootDo |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_match_all_request_with_segment_id(
                segment_id, sort=sort, page=page, page_size=page_size, instant=instant, request_options=request_options
            ),
        )

    async def find_contact_id_by_ac_playload(
        self,
        segment_id: str,
        body: AdditionalCriteriaRootDo | AdditionalCriteriaRootDoDict,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        instant: InstantOrStr | None = Instant.MEMBER,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MatchAllResponseRootDo:
        """Send a ``POST`` request.

        Args:
            segment_id: segmentId
            body: The request body.
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a
                particular score. Examples: "email", "-phone", "score2", "last_name,-first_name"
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            instant: If present, response will return instantly without waiting for the results to be ready
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment and contact evaluation completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment Not Found ``error`` is ``ErrorResponseRootDo |
                RawError``."""
        return unwrap(
            await self._with_raw_response.find_contact_id_by_ac_playload(
                segment_id,
                body,
                sort=sort,
                page=page,
                page_size=page_size,
                instant=instant,
                request_options=request_options,
            ),
        )

    async def get_result_set_by_id(
        self,
        segment_id: str,
        run_id: str,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MatchAllResponseRootDo:
        """If the result-set is not ready yet, the response's ``is_ready`` attribute will be equal to ``false``. The
        match-all request has errored out if the ``is_ready`` attribute is false and the ``run_id_end`` attribute
        contains a valid timestamp`; when this occurs please try your request again or alert the support team. If either
        the RunId or the SegmentId have expired or otherwise do not exist, a 404 with error details will be returned.

        result-sets are cached and returned in the same ``sort`` order that's requested. If the ``sort`` param is not
        provided it defaults to ``id``. You can specify a different ``sort`` order than the original request, however
        this will break the result's cache for this ``runId`` and re-kick-off a new search for results using the same
        ``runId``

        Args:
            segment_id: segmentId
            run_id: A run id
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a
                particular score. Examples: "email", "-phone", "score2", "last_name,-first_name"
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment match all request started and/or completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment or RunId not found ``error`` is ``ErrorResponseRootDo |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_result_set_by_id(
                segment_id, run_id, sort=sort, page=page, page_size=page_size, request_options=request_options
            ),
        )

    async def get_result_set_by_run_id(
        self,
        segment_id: str,
        run_id: str,
        *,
        page: int | None = 1,
        page_size: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MatchAllResponseRootDo:
        """If the result-set is not ready yet, the response's ``is_ready`` attribute will be equal to ``false``. The
        match-all request has errored out if the ``is_ready`` attribute is false and the ``run_id_end`` attribute
        contains a valid timestamp`; when this occurs please try your request again or alert the support team. If either
        the RunId or the SegmentId have expired or otherwise do not exist, a 404 with error details will be returned.

        Sorting is not supported for this endpoint. This endpoint can be used to pull results from a Match All or a
        Match Some request. The original sort value will be preserved and there is no risk kicking off a new request

        Args:
            segment_id: segmentId
            run_id: A run id
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segment match all request started and/or completed

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Segment or RunId not found ``error`` is ``ErrorResponseRootDo |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_result_set_by_run_id(
                segment_id, run_id, page=page, page_size=page_size, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMatchAllWithRawResponse:
        return self._with_raw_response


class MatchAllWithRawResponse(BaseRawResponse[RawClient, Server]):
    def create_match_all_request(
        self,
        body: RootDo | RootDoDict,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        instant: InstantOrStr | None = Instant.MEMBER,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MatchAllResponseRootDo, CreateMatchAllRequestErrorBody]:
        """Find all Contact Id's that match the given Segment. The provided segment will be saved with a 24 hour TTL. A
        new match-all request will be initiated. If results are not ready within 4 seconds, a response that lacks a
        result-set will be returned. Use the returned segmentId and runId to poll and check back later to see if the
        result-set is ready.

        Args:
            body: The request body.
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>, field<custom-field-id>. The score<score-id> option will
                sort off of the value of a particular score. The field<custom-field-id> option will sort off of the
                value of a particular custom field.
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            instant: If present, API will return instantly with a runId without waiting for up to 4 seconds for the
                results to be ready. Useful if you want to kick off a match-all request but don't need the results
                immediately
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentMatchAll"),
            query_params=[
                param[SortOrStr | None]("sort", sort),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[InstantOrStr | None]("instant", instant),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RootDo | RootDoDict](body),
            decoder=json_decoder[MatchAllResponseRootDo],
            error_mapper=create_match_all_request_error_mapper,
            request_options=request_options,
        )

    def create_match_all_request_with_segment_id(
        self,
        segment_id: str,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        instant: InstantOrStr | None = Instant.MEMBER,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MatchAllResponseRootDo, CreateMatchAllRequestWithSegmentIdErrorBody]:
        """A new match-all request will be initiated. If results are not ready within 4 seconds, a response that lacks a
        result-set will be returned and the response's ``is_ready`` attribute will be equal to ``false``. Use the
        returned segmentId and runId to poll and check back later to see if the result-set is ready

        Args:
            segment_id: A segment id
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a
                particular score. Examples: "email", "-phone", "score2", "last_name,-first_name"
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            instant: If present, API will return instantly with a runId without waiting for up to 4 seconds for the
                results to be ready. Useful if you want to kick off a match-all request but don't need the results
                immediately
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentMatchAll/{segmentId}"),
            path_params=[param[str]("segmentId", segment_id)],
            query_params=[
                param[SortOrStr | None]("sort", sort),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[InstantOrStr | None]("instant", instant),
            ],
            decoder=json_decoder[MatchAllResponseRootDo],
            error_mapper=create_match_all_request_with_segment_id_error_mapper,
            request_options=request_options,
        )

    def find_contact_id_by_ac_playload(
        self,
        segment_id: str,
        body: AdditionalCriteriaRootDo | AdditionalCriteriaRootDoDict,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        instant: InstantOrStr | None = Instant.MEMBER,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MatchAllResponseRootDo, FindContactIdByAcPlayloadErrorBody]:
        """Send a ``POST`` request.

        Args:
            segment_id: segmentId
            body: The request body.
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a
                particular score. Examples: "email", "-phone", "score2", "last_name,-first_name"
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            instant: If present, response will return instantly without waiting for the results to be ready
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentMatchSome/{segmentId}"),
            path_params=[param[str]("segmentId", segment_id)],
            query_params=[
                param[SortOrStr | None]("sort", sort),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[InstantOrStr | None]("instant", instant),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AdditionalCriteriaRootDo | AdditionalCriteriaRootDoDict](body),
            decoder=json_decoder[MatchAllResponseRootDo],
            error_mapper=find_contact_id_by_ac_playload_error_mapper,
            request_options=request_options,
        )

    def get_result_set_by_id(
        self,
        segment_id: str,
        run_id: str,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MatchAllResponseRootDo, GetResultSetByIdErrorBody]:
        """If the result-set is not ready yet, the response's ``is_ready`` attribute will be equal to ``false``. The
        match-all request has errored out if the ``is_ready`` attribute is false and the ``run_id_end`` attribute
        contains a valid timestamp`; when this occurs please try your request again or alert the support team. If either
        the RunId or the SegmentId have expired or otherwise do not exist, a 404 with error details will be returned.

        result-sets are cached and returned in the same ``sort`` order that's requested. If the ``sort`` param is not
        provided it defaults to ``id``. You can specify a different ``sort`` order than the original request, however
        this will break the result's cache for this ``runId`` and re-kick-off a new search for results using the same
        ``runId``

        Args:
            segment_id: segmentId
            run_id: A run id
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a
                particular score. Examples: "email", "-phone", "score2", "last_name,-first_name"
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentMatchAll/{segmentId}/{runId}"),
            path_params=[param[str]("segmentId", segment_id), param[str]("runId", run_id)],
            query_params=[
                param[SortOrStr | None]("sort", sort),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
            ],
            decoder=json_decoder[MatchAllResponseRootDo],
            error_mapper=get_result_set_by_id_error_mapper,
            request_options=request_options,
        )

    def get_result_set_by_run_id(
        self,
        segment_id: str,
        run_id: str,
        *,
        page: int | None = 1,
        page_size: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MatchAllResponseRootDo, GetResultSetByRunIdErrorBody]:
        """If the result-set is not ready yet, the response's ``is_ready`` attribute will be equal to ``false``. The
        match-all request has errored out if the ``is_ready`` attribute is false and the ``run_id_end`` attribute
        contains a valid timestamp`; when this occurs please try your request again or alert the support team. If either
        the RunId or the SegmentId have expired or otherwise do not exist, a 404 with error details will be returned.

        Sorting is not supported for this endpoint. This endpoint can be used to pull results from a Match All or a
        Match Some request. The original sort value will be preserved and there is no risk kicking off a new request

        Args:
            segment_id: segmentId
            run_id: A run id
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentMatchSome/{segmentId}/{runId}"),
            path_params=[param[str]("segmentId", segment_id), param[str]("runId", run_id)],
            query_params=[param[int | None]("page", page), param[int | None]("page_size", page_size)],
            decoder=json_decoder[MatchAllResponseRootDo],
            error_mapper=get_result_set_by_run_id_error_mapper,
            request_options=request_options,
        )


class AsyncMatchAllWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def create_match_all_request(
        self,
        body: RootDo | RootDoDict,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        instant: InstantOrStr | None = Instant.MEMBER,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MatchAllResponseRootDo, CreateMatchAllRequestErrorBody]:
        """Find all Contact Id's that match the given Segment. The provided segment will be saved with a 24 hour TTL. A
        new match-all request will be initiated. If results are not ready within 4 seconds, a response that lacks a
        result-set will be returned. Use the returned segmentId and runId to poll and check back later to see if the
        result-set is ready.

        Args:
            body: The request body.
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>, field<custom-field-id>. The score<score-id> option will
                sort off of the value of a particular score. The field<custom-field-id> option will sort off of the
                value of a particular custom field.
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            instant: If present, API will return instantly with a runId without waiting for up to 4 seconds for the
                results to be ready. Useful if you want to kick off a match-all request but don't need the results
                immediately
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentMatchAll"),
            query_params=[
                param[SortOrStr | None]("sort", sort),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[InstantOrStr | None]("instant", instant),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RootDo | RootDoDict](body),
            decoder=async_json_decoder[MatchAllResponseRootDo],
            error_mapper=create_match_all_request_error_mapper,
            request_options=request_options,
        )

    async def create_match_all_request_with_segment_id(
        self,
        segment_id: str,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        instant: InstantOrStr | None = Instant.MEMBER,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MatchAllResponseRootDo, CreateMatchAllRequestWithSegmentIdErrorBody]:
        """A new match-all request will be initiated. If results are not ready within 4 seconds, a response that lacks a
        result-set will be returned and the response's ``is_ready`` attribute will be equal to ``false``. Use the
        returned segmentId and runId to poll and check back later to see if the result-set is ready

        Args:
            segment_id: A segment id
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a
                particular score. Examples: "email", "-phone", "score2", "last_name,-first_name"
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            instant: If present, API will return instantly with a runId without waiting for up to 4 seconds for the
                results to be ready. Useful if you want to kick off a match-all request but don't need the results
                immediately
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentMatchAll/{segmentId}"),
            path_params=[param[str]("segmentId", segment_id)],
            query_params=[
                param[SortOrStr | None]("sort", sort),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[InstantOrStr | None]("instant", instant),
            ],
            decoder=async_json_decoder[MatchAllResponseRootDo],
            error_mapper=create_match_all_request_with_segment_id_error_mapper,
            request_options=request_options,
        )

    async def find_contact_id_by_ac_playload(
        self,
        segment_id: str,
        body: AdditionalCriteriaRootDo | AdditionalCriteriaRootDoDict,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        instant: InstantOrStr | None = Instant.MEMBER,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MatchAllResponseRootDo, FindContactIdByAcPlayloadErrorBody]:
        """Send a ``POST`` request.

        Args:
            segment_id: segmentId
            body: The request body.
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a
                particular score. Examples: "email", "-phone", "score2", "last_name,-first_name"
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            instant: If present, response will return instantly without waiting for the results to be ready
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentMatchSome/{segmentId}"),
            path_params=[param[str]("segmentId", segment_id)],
            query_params=[
                param[SortOrStr | None]("sort", sort),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[InstantOrStr | None]("instant", instant),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AdditionalCriteriaRootDo | AdditionalCriteriaRootDoDict](body),
            decoder=async_json_decoder[MatchAllResponseRootDo],
            error_mapper=find_contact_id_by_ac_playload_error_mapper,
            request_options=request_options,
        )

    async def get_result_set_by_id(
        self,
        segment_id: str,
        run_id: str,
        *,
        sort: SortOrStr | None = Sort.ID,
        page: int | None = 1,
        page_size: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MatchAllResponseRootDo, GetResultSetByIdErrorBody]:
        """If the result-set is not ready yet, the response's ``is_ready`` attribute will be equal to ``false``. The
        match-all request has errored out if the ``is_ready`` attribute is false and the ``run_id_end`` attribute
        contains a valid timestamp`; when this occurs please try your request again or alert the support team. If either
        the RunId or the SegmentId have expired or otherwise do not exist, a 404 with error details will be returned.

        result-sets are cached and returned in the same ``sort`` order that's requested. If the ``sort`` param is not
        provided it defaults to ``id``. You can specify a different ``sort`` order than the original request, however
        this will break the result's cache for this ``runId`` and re-kick-off a new search for results using the same
        ``runId``

        Args:
            segment_id: segmentId
            run_id: A run id
            sort: Comma delimited list of fields for which to sort the results. Optionally prepended with a dash sign to
                indicate descending order. Allowed fields: id, email, phone, first_name, last_name, full_name, cdate,
                udate, account_name, score, score<score-id>. The score<score-id> option will sort off of the value of a
                particular score. Examples: "email", "-phone", "score2", "last_name,-first_name"
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentMatchAll/{segmentId}/{runId}"),
            path_params=[param[str]("segmentId", segment_id), param[str]("runId", run_id)],
            query_params=[
                param[SortOrStr | None]("sort", sort),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
            ],
            decoder=async_json_decoder[MatchAllResponseRootDo],
            error_mapper=get_result_set_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_result_set_by_run_id(
        self,
        segment_id: str,
        run_id: str,
        *,
        page: int | None = 1,
        page_size: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MatchAllResponseRootDo, GetResultSetByRunIdErrorBody]:
        """If the result-set is not ready yet, the response's ``is_ready`` attribute will be equal to ``false``. The
        match-all request has errored out if the ``is_ready`` attribute is false and the ``run_id_end`` attribute
        contains a valid timestamp`; when this occurs please try your request again or alert the support team. If either
        the RunId or the SegmentId have expired or otherwise do not exist, a 404 with error details will be returned.

        Sorting is not supported for this endpoint. This endpoint can be used to pull results from a Match All or a
        Match Some request. The original sort value will be preserved and there is no risk kicking off a new request

        Args:
            segment_id: segmentId
            run_id: A run id
            page: Page Number
            page_size: Page Size. Maximum: 10,000
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_segments_count_history_api("/api/3/segmentMatchSome/{segmentId}/{runId}"),
            path_params=[param[str]("segmentId", segment_id), param[str]("runId", run_id)],
            query_params=[param[int | None]("page", page), param[int | None]("page_size", page_size)],
            decoder=async_json_decoder[MatchAllResponseRootDo],
            error_mapper=get_result_set_by_run_id_error_mapper,
            request_options=request_options,
        )

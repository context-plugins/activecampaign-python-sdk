from __future__ import annotations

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
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.retrieve_a_score_error import RetrieveAScoreErrorBody, retrieve_a_score_error_mapper
from ..models.scores_response import ScoresResponse
from ..models.scores_response_list_all_scores import ScoresResponseListAllScores
from ..server.server import Server


class Scores:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ScoresWithRawResponse(client, server, auth)

    def list_all_scores(self, *, request_options: RequestOptionsOrDict | None = None) -> ScoresResponseListAllScores:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_all_scores(request_options=request_options))

    def retrieve_a_score(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> ScoresResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the score to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Scores404ErrorRetrieveAScore | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_score(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> ScoresWithRawResponse:
        return self._with_raw_response


class AsyncScores:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncScoresWithRawResponse(client, server, auth)

    async def list_all_scores(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ScoresResponseListAllScores:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_all_scores(request_options=request_options))

    async def retrieve_a_score(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ScoresResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the score to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Scores404ErrorRetrieveAScore | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_score(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncScoresWithRawResponse:
        return self._with_raw_response


class ScoresWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_all_scores(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScoresResponseListAllScores, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/scores"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ScoresResponseListAllScores],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def retrieve_a_score(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScoresResponse, RetrieveAScoreErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the score to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/scores/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ScoresResponse],
            error_mapper=retrieve_a_score_error_mapper,
            request_options=request_options,
        )


class AsyncScoresWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_all_scores(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScoresResponseListAllScores, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/scores"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ScoresResponseListAllScores],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def retrieve_a_score(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScoresResponse, RetrieveAScoreErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the score to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/scores/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ScoresResponse],
            error_mapper=retrieve_a_score_error_mapper,
            request_options=request_options,
        )

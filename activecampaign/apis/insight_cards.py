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
from ..errors.get_insight_cards_get_list_latest_error import (
    GetInsightCardsGetListLatestErrorBody,
    get_insight_cards_get_list_latest_error_mapper,
)
from ..errors.patch_insight_cards_update_state_error import (
    PatchInsightCardsUpdateStateErrorBody,
    patch_insight_cards_update_state_error_mapper,
)
from ..models.insight_card_response import InsightCardResponse
from ..models.update_state_insight_card_request import UpdateStateInsightCardRequest, UpdateStateInsightCardRequestDict
from ..server.server import Server


class InsightCards:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InsightCardsWithRawResponse(client, server, auth)

    def get_insight_cards_get_list_latest(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[InsightCardResponse]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Insight Cards list for the partner

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(self._with_raw_response.get_insight_cards_get_list_latest(request_options=request_options))

    def patch_insight_cards_update_state(
        self,
        id_: str,
        body: UpdateStateInsightCardRequest | UpdateStateInsightCardRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InsightCardResponse:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Insight Card state update successfully

        Raises:
            ApiError: Bad Request Authorization error Not Found Unprocessable Content ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            self._with_raw_response.patch_insight_cards_update_state(id_, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> InsightCardsWithRawResponse:
        return self._with_raw_response


class AsyncInsightCards:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInsightCardsWithRawResponse(client, server, auth)

    async def get_insight_cards_get_list_latest(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[InsightCardResponse]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Insight Cards list for the partner

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(await self._with_raw_response.get_insight_cards_get_list_latest(request_options=request_options))

    async def patch_insight_cards_update_state(
        self,
        id_: str,
        body: UpdateStateInsightCardRequest | UpdateStateInsightCardRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InsightCardResponse:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Insight Card state update successfully

        Raises:
            ApiError: Bad Request Authorization error Not Found Unprocessable Content ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            await self._with_raw_response.patch_insight_cards_update_state(id_, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncInsightCardsWithRawResponse:
        return self._with_raw_response


class InsightCardsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_insight_cards_get_list_latest(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[InsightCardResponse], GetInsightCardsGetListLatestErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/insight-cards/v1/insights"),
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=json_decoder[list[InsightCardResponse]],
            error_mapper=get_insight_cards_get_list_latest_error_mapper,
            request_options=request_options,
        )

    def patch_insight_cards_update_state(
        self,
        id_: str,
        body: UpdateStateInsightCardRequest | UpdateStateInsightCardRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InsightCardResponse, PatchInsightCardsUpdateStateErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/insight-cards/v1/insights/{id}"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateStateInsightCardRequest | UpdateStateInsightCardRequestDict](body),
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=json_decoder[InsightCardResponse],
            error_mapper=patch_insight_cards_update_state_error_mapper,
            request_options=request_options,
        )


class AsyncInsightCardsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_insight_cards_get_list_latest(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[InsightCardResponse], GetInsightCardsGetListLatestErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/insight-cards/v1/insights"),
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=async_json_decoder[list[InsightCardResponse]],
            error_mapper=get_insight_cards_get_list_latest_error_mapper,
            request_options=request_options,
        )

    async def patch_insight_cards_update_state(
        self,
        id_: str,
        body: UpdateStateInsightCardRequest | UpdateStateInsightCardRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InsightCardResponse, PatchInsightCardsUpdateStateErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/insight-cards/v1/insights/{id}"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateStateInsightCardRequest | UpdateStateInsightCardRequestDict](body),
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=async_json_decoder[InsightCardResponse],
            error_mapper=patch_insight_cards_update_state_error_mapper,
            request_options=request_options,
        )

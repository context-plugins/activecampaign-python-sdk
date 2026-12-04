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
    raw_error_response,
    unwrap,
)
from ..models.credits_response import CreditsResponse
from ..server.server import Server


class Credits:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreditsWithRawResponse(client, server, auth)

    def get_sms_credit_data(self, *, request_options: RequestOptionsOrDict | None = None) -> CreditsResponse:
        """Retrieve the current period's sms credit usage and remaining balance

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sms Credits for this period

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_sms_credit_data(request_options=request_options))

    @property
    def with_raw_response(self) -> CreditsWithRawResponse:
        return self._with_raw_response


class AsyncCredits:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreditsWithRawResponse(client, server, auth)

    async def get_sms_credit_data(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> CreditsResponse:
        """Retrieve the current period's sms credit usage and remaining balance

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sms Credits for this period

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_sms_credit_data(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreditsWithRawResponse:
        return self._with_raw_response


class CreditsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_sms_credit_data(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CreditsResponse, RawError]:
        """Retrieve the current period's sms credit usage and remaining balance

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/credits"),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[CreditsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncCreditsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_sms_credit_data(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CreditsResponse, RawError]:
        """Retrieve the current period's sms credit usage and remaining balance

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/credits"),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[CreditsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

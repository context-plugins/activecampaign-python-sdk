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
    unwrap,
)
from ..errors.get_locales_get_catalogs_error import (
    GetLocalesGetCatalogsErrorBody,
    get_locales_get_catalogs_error_mapper,
)
from ..models.locale_catalogs_response import LocaleCatalogsResponse
from ..server.server import Server


class Locales:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LocalesWithRawResponse(client, server, auth)

    def get_locales_get_catalogs(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> LocaleCatalogsResponse:
        """Returns the same catalogs ARC uses to validate the language and timezone fields on the child-account PUT
        endpoint, so dropdowns and write-side validation stay in sync.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Supported language and timezone catalogs for the account-edit dropdowns.

        Raises:
            ApiError: Bad Request Authorization error Not Found ARC is unreachable. ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(self._with_raw_response.get_locales_get_catalogs(request_options=request_options))

    @property
    def with_raw_response(self) -> LocalesWithRawResponse:
        return self._with_raw_response


class AsyncLocales:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLocalesWithRawResponse(client, server, auth)

    async def get_locales_get_catalogs(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> LocaleCatalogsResponse:
        """Returns the same catalogs ARC uses to validate the language and timezone fields on the child-account PUT
        endpoint, so dropdowns and write-side validation stay in sync.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Supported language and timezone catalogs for the account-edit dropdowns.

        Raises:
            ApiError: Bad Request Authorization error Not Found ARC is unreachable. ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(await self._with_raw_response.get_locales_get_catalogs(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLocalesWithRawResponse:
        return self._with_raw_response


class LocalesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_locales_get_catalogs(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[LocaleCatalogsResponse, GetLocalesGetCatalogsErrorBody]:
        """Returns the same catalogs ARC uses to validate the language and timezone fields on the child-account PUT
        endpoint, so dropdowns and write-side validation stay in sync.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/locales/v1/catalogs"),
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=json_decoder[LocaleCatalogsResponse],
            error_mapper=get_locales_get_catalogs_error_mapper,
            request_options=request_options,
        )


class AsyncLocalesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_locales_get_catalogs(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[LocaleCatalogsResponse, GetLocalesGetCatalogsErrorBody]:
        """Returns the same catalogs ARC uses to validate the language and timezone fields on the child-account PUT
        endpoint, so dropdowns and write-side validation stay in sync.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/locales/v1/catalogs"),
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=async_json_decoder[LocaleCatalogsResponse],
            error_mapper=get_locales_get_catalogs_error_mapper,
            request_options=request_options,
        )

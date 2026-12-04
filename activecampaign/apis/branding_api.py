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
from ..errors.brandings_error import BrandingsErrorBody, brandings_error_mapper
from ..errors.get_branding_error import GetBrandingErrorBody, get_branding_error_mapper
from ..errors.update_branding_error import UpdateBrandingErrorBody, update_branding_error_mapper
from ..models.brandings_request import BrandingsRequest, BrandingsRequestDict
from ..models.brandings_response import BrandingsResponse
from ..models.brandings_response_brandings import BrandingsResponseBrandings
from ..server.server import Server


class BrandingApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BrandingApiWithRawResponse(client, server, auth)

    def brandings(
        self, *, api_key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> BrandingsResponseBrandings:
        """List all existing branding resources

        Args:
            api_key: ActiveCampaign API key
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.brandings(api_key=api_key, request_options=request_options))

    def get_branding(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> BrandingsResponse:
        """Retrieve an existing branding resource

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_branding(id_, request_options=request_options))

    def update_branding(
        self,
        *,
        id_: int = 1,
        body: BrandingsRequest | BrandingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BrandingsResponse:
        """Update an existing branding resource

        Args:
            id_: Branding ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.update_branding(id_=id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> BrandingApiWithRawResponse:
        return self._with_raw_response


class AsyncBrandingApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBrandingApiWithRawResponse(client, server, auth)

    async def brandings(
        self, *, api_key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> BrandingsResponseBrandings:
        """List all existing branding resources

        Args:
            api_key: ActiveCampaign API key
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.brandings(api_key=api_key, request_options=request_options))

    async def get_branding(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> BrandingsResponse:
        """Retrieve an existing branding resource

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_branding(id_, request_options=request_options))

    async def update_branding(
        self,
        *,
        id_: int = 1,
        body: BrandingsRequest | BrandingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BrandingsResponse:
        """Update an existing branding resource

        Args:
            id_: Branding ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.update_branding(id_=id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncBrandingApiWithRawResponse:
        return self._with_raw_response


class BrandingApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def brandings(
        self, *, api_key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[BrandingsResponseBrandings, BrandingsErrorBody]:
        """List all existing branding resources

        Args:
            api_key: ActiveCampaign API key
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/brandings"),
            query_params=[param[str | None]("api_key", api_key)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[BrandingsResponseBrandings],
            error_mapper=brandings_error_mapper,
            request_options=request_options,
        )

    def get_branding(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[BrandingsResponse, GetBrandingErrorBody]:
        """Retrieve an existing branding resource

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/brandings/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[BrandingsResponse],
            error_mapper=get_branding_error_mapper,
            request_options=request_options,
        )

    def update_branding(
        self,
        *,
        id_: int = 1,
        body: BrandingsRequest | BrandingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BrandingsResponse, UpdateBrandingErrorBody]:
        """Update an existing branding resource

        Args:
            id_: Branding ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/brandings/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BrandingsRequest | BrandingsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[BrandingsResponse],
            error_mapper=update_branding_error_mapper,
            request_options=request_options,
        )


class AsyncBrandingApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def brandings(
        self, *, api_key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[BrandingsResponseBrandings, BrandingsErrorBody]:
        """List all existing branding resources

        Args:
            api_key: ActiveCampaign API key
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/brandings"),
            query_params=[param[str | None]("api_key", api_key)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[BrandingsResponseBrandings],
            error_mapper=brandings_error_mapper,
            request_options=request_options,
        )

    async def get_branding(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[BrandingsResponse, GetBrandingErrorBody]:
        """Retrieve an existing branding resource

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/brandings/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[BrandingsResponse],
            error_mapper=get_branding_error_mapper,
            request_options=request_options,
        )

    async def update_branding(
        self,
        *,
        id_: int = 1,
        body: BrandingsRequest | BrandingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BrandingsResponse, UpdateBrandingErrorBody]:
        """Update an existing branding resource

        Args:
            id_: Branding ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/brandings/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BrandingsRequest | BrandingsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[BrandingsResponse],
            error_mapper=update_branding_error_mapper,
            request_options=request_options,
        )

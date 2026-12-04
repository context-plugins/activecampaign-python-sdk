from __future__ import annotations

from typing import Any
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
from ..errors.enable_disable_site_tracking_error import (
    EnableDisableSiteTrackingErrorBody,
    enable_disable_site_tracking_error_mapper,
)
from ..errors.retrieve_site_tracking_code_error import (
    RetrieveSiteTrackingCodeErrorBody,
    retrieve_site_tracking_code_error_mapper,
)
from ..errors.retrieve_site_tracking_status_error import (
    RetrieveSiteTrackingStatusErrorBody,
    retrieve_site_tracking_status_error_mapper,
)
from ..models.site_tracking_request import SiteTrackingRequest, SiteTrackingRequestDict
from ..models.site_tracking_response import SiteTrackingResponse
from ..server.server import Server


class SiteTrackingApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SiteTrackingApiWithRawResponse(client, server, auth)

    def enable_disable_site_tracking(
        self,
        *,
        body: SiteTrackingRequest | SiteTrackingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SiteTrackingResponse:
        """Enable or disable site tracking

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.enable_disable_site_tracking(body=body, request_options=request_options))

    def retrieve_site_tracking_code(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Get site tracking code

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.retrieve_site_tracking_code(request_options=request_options))

    def retrieve_site_tracking_status(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> SiteTrackingResponse:
        """Get site tracking status (enabled or disabled)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.retrieve_site_tracking_status(request_options=request_options))

    @property
    def with_raw_response(self) -> SiteTrackingApiWithRawResponse:
        return self._with_raw_response


class AsyncSiteTrackingApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSiteTrackingApiWithRawResponse(client, server, auth)

    async def enable_disable_site_tracking(
        self,
        *,
        body: SiteTrackingRequest | SiteTrackingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SiteTrackingResponse:
        """Enable or disable site tracking

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.enable_disable_site_tracking(body=body, request_options=request_options)
        )

    async def retrieve_site_tracking_code(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """Get site tracking code

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_site_tracking_code(request_options=request_options))

    async def retrieve_site_tracking_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SiteTrackingResponse:
        """Get site tracking status (enabled or disabled)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_site_tracking_status(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSiteTrackingApiWithRawResponse:
        return self._with_raw_response


class SiteTrackingApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def enable_disable_site_tracking(
        self,
        *,
        body: SiteTrackingRequest | SiteTrackingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SiteTrackingResponse, EnableDisableSiteTrackingErrorBody]:
        """Enable or disable site tracking

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/siteTracking"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SiteTrackingRequest | SiteTrackingRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[SiteTrackingResponse],
            error_mapper=enable_disable_site_tracking_error_mapper,
            request_options=request_options,
        )

    def retrieve_site_tracking_code(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RetrieveSiteTrackingCodeErrorBody]:
        """Get site tracking code

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/siteTracking/code"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=retrieve_site_tracking_code_error_mapper,
            request_options=request_options,
        )

    def retrieve_site_tracking_status(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SiteTrackingResponse, RetrieveSiteTrackingStatusErrorBody]:
        """Get site tracking status (enabled or disabled)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/siteTracking"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[SiteTrackingResponse],
            error_mapper=retrieve_site_tracking_status_error_mapper,
            request_options=request_options,
        )


class AsyncSiteTrackingApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def enable_disable_site_tracking(
        self,
        *,
        body: SiteTrackingRequest | SiteTrackingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SiteTrackingResponse, EnableDisableSiteTrackingErrorBody]:
        """Enable or disable site tracking

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/siteTracking"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SiteTrackingRequest | SiteTrackingRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[SiteTrackingResponse],
            error_mapper=enable_disable_site_tracking_error_mapper,
            request_options=request_options,
        )

    async def retrieve_site_tracking_code(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RetrieveSiteTrackingCodeErrorBody]:
        """Get site tracking code

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/siteTracking/code"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=retrieve_site_tracking_code_error_mapper,
            request_options=request_options,
        )

    async def retrieve_site_tracking_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SiteTrackingResponse, RetrieveSiteTrackingStatusErrorBody]:
        """Get site tracking status (enabled or disabled)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/siteTracking"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[SiteTrackingResponse],
            error_mapper=retrieve_site_tracking_status_error_mapper,
            request_options=request_options,
        )

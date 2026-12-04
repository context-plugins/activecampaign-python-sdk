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
from ..errors.get_files_quota_status_error import GetFilesQuotaStatusErrorBody, get_files_quota_status_error_mapper
from ..models.quota_status_response import QuotaStatusResponse
from ..server.server import Server


class Files:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FilesWithRawResponse(client, server, auth)

    def get_files_quota_status(self, *, request_options: RequestOptionsOrDict | None = None) -> QuotaStatusResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Storage quota status

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(self._with_raw_response.get_files_quota_status(request_options=request_options))

    @property
    def with_raw_response(self) -> FilesWithRawResponse:
        return self._with_raw_response


class AsyncFiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFilesWithRawResponse(client, server, auth)

    async def get_files_quota_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> QuotaStatusResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Storage quota status

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(await self._with_raw_response.get_files_quota_status(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFilesWithRawResponse:
        return self._with_raw_response


class FilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_files_quota_status(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[QuotaStatusResponse, GetFilesQuotaStatusErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/files/v1/quota"),
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=json_decoder[QuotaStatusResponse],
            error_mapper=get_files_quota_status_error_mapper,
            request_options=request_options,
        )


class AsyncFilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_files_quota_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[QuotaStatusResponse, GetFilesQuotaStatusErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/files/v1/quota"),
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=async_json_decoder[QuotaStatusResponse],
            error_mapper=get_files_quota_status_error_mapper,
            request_options=request_options,
        )

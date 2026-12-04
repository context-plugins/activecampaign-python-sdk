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
from ..errors.get_crm_sync_settings_get_error import (
    GetCrmSyncSettingsGetErrorBody,
    get_crm_sync_settings_get_error_mapper,
)
from ..errors.put_crm_sync_settings_update_error import (
    PutCrmSyncSettingsUpdateErrorBody,
    put_crm_sync_settings_update_error_mapper,
)
from ..models.settings_response import SettingsResponse
from ..models.update_settings_request import UpdateSettingsRequest, UpdateSettingsRequestDict
from ..server.server import Server


class CrmSyncSettings:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CrmSyncSettingsWithRawResponse(client, server, auth)

    def get_crm_sync_settings_get(self, *, request_options: RequestOptionsOrDict | None = None) -> SettingsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current sync settings

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(self._with_raw_response.get_crm_sync_settings_get(request_options=request_options))

    def put_crm_sync_settings_update(
        self,
        body: UpdateSettingsRequest | UpdateSettingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SettingsResponse:
        """Send a ``PUT`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Settings updated successfully

        Raises:
            ApiError: Bad Request Authorization error Not Found Validation error ``error`` is ``ApiErrorResponse | Any |
                RawError``."""
        return unwrap(self._with_raw_response.put_crm_sync_settings_update(body, request_options=request_options))

    @property
    def with_raw_response(self) -> CrmSyncSettingsWithRawResponse:
        return self._with_raw_response


class AsyncCrmSyncSettings:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCrmSyncSettingsWithRawResponse(client, server, auth)

    async def get_crm_sync_settings_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SettingsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current sync settings

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(await self._with_raw_response.get_crm_sync_settings_get(request_options=request_options))

    async def put_crm_sync_settings_update(
        self,
        body: UpdateSettingsRequest | UpdateSettingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SettingsResponse:
        """Send a ``PUT`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Settings updated successfully

        Raises:
            ApiError: Bad Request Authorization error Not Found Validation error ``error`` is ``ApiErrorResponse | Any |
                RawError``."""
        return unwrap(await self._with_raw_response.put_crm_sync_settings_update(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCrmSyncSettingsWithRawResponse:
        return self._with_raw_response


class CrmSyncSettingsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_crm_sync_settings_get(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SettingsResponse, GetCrmSyncSettingsGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/crm-sync/v1/settings"),
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=json_decoder[SettingsResponse],
            error_mapper=get_crm_sync_settings_get_error_mapper,
            request_options=request_options,
        )

    def put_crm_sync_settings_update(
        self,
        body: UpdateSettingsRequest | UpdateSettingsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SettingsResponse, PutCrmSyncSettingsUpdateErrorBody]:
        """Send a ``PUT`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/crm-sync/v1/settings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateSettingsRequest | UpdateSettingsRequestDict](body),
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=json_decoder[SettingsResponse],
            error_mapper=put_crm_sync_settings_update_error_mapper,
            request_options=request_options,
        )


class AsyncCrmSyncSettingsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_crm_sync_settings_get(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SettingsResponse, GetCrmSyncSettingsGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/crm-sync/v1/settings"),
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=async_json_decoder[SettingsResponse],
            error_mapper=get_crm_sync_settings_get_error_mapper,
            request_options=request_options,
        )

    async def put_crm_sync_settings_update(
        self,
        body: UpdateSettingsRequest | UpdateSettingsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SettingsResponse, PutCrmSyncSettingsUpdateErrorBody]:
        """Send a ``PUT`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/crm-sync/v1/settings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateSettingsRequest | UpdateSettingsRequestDict](body),
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=async_json_decoder[SettingsResponse],
            error_mapper=put_crm_sync_settings_update_error_mapper,
            request_options=request_options,
        )

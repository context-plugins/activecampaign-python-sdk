from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_crm_sync_get_pipeline_sync_config_error import (
    GetCrmSyncGetPipelineSyncConfigErrorBody,
    get_crm_sync_get_pipeline_sync_config_error_mapper,
)
from ..errors.get_crm_sync_list_pipelines_error import (
    GetCrmSyncListPipelinesErrorBody,
    get_crm_sync_list_pipelines_error_mapper,
)
from ..errors.put_crm_sync_put_pipeline_sync_config_error import (
    PutCrmSyncPutPipelineSyncConfigErrorBody,
    put_crm_sync_put_pipeline_sync_config_error_mapper,
)
from ..models.enums.sort_by_partners_crm_sync_api import SortByPartnersCrmSyncApi, SortByPartnersCrmSyncApiOrStr
from ..models.enums.sort_direction import SortDirection, SortDirectionOrStr
from ..models.pipeline_list_response import PipelineListResponse
from ..models.pipeline_sync_config_response import PipelineSyncConfigResponse
from ..models.upsert_pipeline_sync_request import UpsertPipelineSyncRequest, UpsertPipelineSyncRequestDict
from ..server.server import Server


class CrmSync:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CrmSyncWithRawResponse(client, server, auth)

    def get_crm_sync_get_pipeline_sync_config(
        self, pipeline_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> PipelineSyncConfigResponse:
        """Send a ``GET`` request.

        Args:
            pipeline_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Saved CRM sync configuration for the pipeline

        Raises:
            ApiError: Bad Request Authorization error Pipeline is not in the reseller catalogue ``error`` is
                ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_crm_sync_get_pipeline_sync_config(pipeline_id, request_options=request_options)
        )

    def get_crm_sync_list_pipelines(
        self,
        *,
        search: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        sort_by: SortByPartnersCrmSyncApiOrStr | None = SortByPartnersCrmSyncApi.PIPELINE_NAME,
        sort_direction: SortDirectionOrStr | None = SortDirection.ASC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PipelineListResponse:
        """Send a ``GET`` request.

        Args:
            search: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            sort_by: Value sent with the request.
            sort_direction: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of HQ pipelines with CRM sync state

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_crm_sync_list_pipelines(
                search=search,
                page=page,
                limit=limit,
                sort_by=sort_by,
                sort_direction=sort_direction,
                request_options=request_options,
            ),
        )

    def put_crm_sync_put_pipeline_sync_config(
        self,
        pipeline_id: int,
        body: UpsertPipelineSyncRequest | UpsertPipelineSyncRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Send a ``PUT`` request.

        Args:
            pipeline_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Configuration saved

        Raises:
            ApiError: Bad Request Authorization error Pipeline is not in the reseller catalogue Validation failed
                ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.put_crm_sync_put_pipeline_sync_config(
                pipeline_id, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CrmSyncWithRawResponse:
        return self._with_raw_response


class AsyncCrmSync:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCrmSyncWithRawResponse(client, server, auth)

    async def get_crm_sync_get_pipeline_sync_config(
        self, pipeline_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PipelineSyncConfigResponse:
        """Send a ``GET`` request.

        Args:
            pipeline_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Saved CRM sync configuration for the pipeline

        Raises:
            ApiError: Bad Request Authorization error Pipeline is not in the reseller catalogue ``error`` is
                ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_crm_sync_get_pipeline_sync_config(
                pipeline_id, request_options=request_options
            ),
        )

    async def get_crm_sync_list_pipelines(
        self,
        *,
        search: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        sort_by: SortByPartnersCrmSyncApiOrStr | None = SortByPartnersCrmSyncApi.PIPELINE_NAME,
        sort_direction: SortDirectionOrStr | None = SortDirection.ASC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PipelineListResponse:
        """Send a ``GET`` request.

        Args:
            search: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            sort_by: Value sent with the request.
            sort_direction: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of HQ pipelines with CRM sync state

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_crm_sync_list_pipelines(
                search=search,
                page=page,
                limit=limit,
                sort_by=sort_by,
                sort_direction=sort_direction,
                request_options=request_options,
            ),
        )

    async def put_crm_sync_put_pipeline_sync_config(
        self,
        pipeline_id: int,
        body: UpsertPipelineSyncRequest | UpsertPipelineSyncRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Send a ``PUT`` request.

        Args:
            pipeline_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Configuration saved

        Raises:
            ApiError: Bad Request Authorization error Pipeline is not in the reseller catalogue Validation failed
                ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.put_crm_sync_put_pipeline_sync_config(
                pipeline_id, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCrmSyncWithRawResponse:
        return self._with_raw_response


class CrmSyncWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_crm_sync_get_pipeline_sync_config(
        self, pipeline_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PipelineSyncConfigResponse, GetCrmSyncGetPipelineSyncConfigErrorBody]:
        """Send a ``GET`` request.

        Args:
            pipeline_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/crm-sync/v1/pipelines/{pipeline_id}/sync"
            ),
            path_params=[param[int]("pipeline_id", pipeline_id)],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[PipelineSyncConfigResponse],
            error_mapper=get_crm_sync_get_pipeline_sync_config_error_mapper,
            request_options=request_options,
        )

    def get_crm_sync_list_pipelines(
        self,
        *,
        search: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        sort_by: SortByPartnersCrmSyncApiOrStr | None = SortByPartnersCrmSyncApi.PIPELINE_NAME,
        sort_direction: SortDirectionOrStr | None = SortDirection.ASC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PipelineListResponse, GetCrmSyncListPipelinesErrorBody]:
        """Send a ``GET`` request.

        Args:
            search: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            sort_by: Value sent with the request.
            sort_direction: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/crm-sync/v1/pipelines"),
            query_params=[
                param[str | None]("search", search),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
                param[SortByPartnersCrmSyncApiOrStr | None]("sort_by", sort_by),
                param[SortDirectionOrStr | None]("sort_direction", sort_direction),
            ],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[PipelineListResponse],
            error_mapper=get_crm_sync_list_pipelines_error_mapper,
            request_options=request_options,
        )

    def put_crm_sync_put_pipeline_sync_config(
        self,
        pipeline_id: int,
        body: UpsertPipelineSyncRequest | UpsertPipelineSyncRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutCrmSyncPutPipelineSyncConfigErrorBody]:
        """Send a ``PUT`` request.

        Args:
            pipeline_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/crm-sync/v1/pipelines/{pipeline_id}/sync"
            ),
            path_params=[param[int]("pipeline_id", pipeline_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpsertPipelineSyncRequest | UpsertPipelineSyncRequestDict](body),
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=empty_response,
            error_mapper=put_crm_sync_put_pipeline_sync_config_error_mapper,
            request_options=request_options,
        )


class AsyncCrmSyncWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_crm_sync_get_pipeline_sync_config(
        self, pipeline_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PipelineSyncConfigResponse, GetCrmSyncGetPipelineSyncConfigErrorBody]:
        """Send a ``GET`` request.

        Args:
            pipeline_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/crm-sync/v1/pipelines/{pipeline_id}/sync"
            ),
            path_params=[param[int]("pipeline_id", pipeline_id)],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[PipelineSyncConfigResponse],
            error_mapper=get_crm_sync_get_pipeline_sync_config_error_mapper,
            request_options=request_options,
        )

    async def get_crm_sync_list_pipelines(
        self,
        *,
        search: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        sort_by: SortByPartnersCrmSyncApiOrStr | None = SortByPartnersCrmSyncApi.PIPELINE_NAME,
        sort_direction: SortDirectionOrStr | None = SortDirection.ASC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PipelineListResponse, GetCrmSyncListPipelinesErrorBody]:
        """Send a ``GET`` request.

        Args:
            search: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            sort_by: Value sent with the request.
            sort_direction: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/crm-sync/v1/pipelines"),
            query_params=[
                param[str | None]("search", search),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
                param[SortByPartnersCrmSyncApiOrStr | None]("sort_by", sort_by),
                param[SortDirectionOrStr | None]("sort_direction", sort_direction),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[PipelineListResponse],
            error_mapper=get_crm_sync_list_pipelines_error_mapper,
            request_options=request_options,
        )

    async def put_crm_sync_put_pipeline_sync_config(
        self,
        pipeline_id: int,
        body: UpsertPipelineSyncRequest | UpsertPipelineSyncRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutCrmSyncPutPipelineSyncConfigErrorBody]:
        """Send a ``PUT`` request.

        Args:
            pipeline_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/crm-sync/v1/pipelines/{pipeline_id}/sync"
            ),
            path_params=[param[int]("pipeline_id", pipeline_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpsertPipelineSyncRequest | UpsertPipelineSyncRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_empty_response,
            error_mapper=put_crm_sync_put_pipeline_sync_config_error_mapper,
            request_options=request_options,
        )

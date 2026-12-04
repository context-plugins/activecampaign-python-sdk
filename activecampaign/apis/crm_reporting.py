from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_crm_reporting_list_pipelines_error import (
    GetCrmReportingListPipelinesErrorBody,
    get_crm_reporting_list_pipelines_error_mapper,
)
from ..errors.get_crm_reporting_pipelines_summary_error import (
    GetCrmReportingPipelinesSummaryErrorBody,
    get_crm_reporting_pipelines_summary_error_mapper,
)
from ..models.pipelines_list_response import PipelinesListResponse
from ..models.pipelines_summary_response import PipelinesSummaryResponse
from ..server.server import Server


class CrmReporting:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CrmReportingWithRawResponse(client, server, auth)

    def get_crm_reporting_list_pipelines(
        self,
        start_date: Date,
        end_date: Date,
        *,
        timezone: str | None = "UTC",
        search: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PipelinesListResponse:
        """Send a ``GET`` request.

        Args:
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            timezone: Value sent with the request.
            search: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Top Deals: per-pipeline counts, conversion, revenue, and top child account.

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_crm_reporting_list_pipelines(
                start_date,
                end_date,
                timezone=timezone,
                search=search,
                page=page,
                limit=limit,
                request_options=request_options,
            ),
        )

    def get_crm_reporting_pipelines_summary(
        self,
        start_date: Date,
        end_date: Date,
        *,
        timezone: str | None = "UTC",
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PipelinesSummaryResponse:
        """Send a ``GET`` request.

        Args:
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            timezone: Value sent with the request.
            search: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Top Deals: aggregate summary rolled up across all sync-enabled pipelines.

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_crm_reporting_pipelines_summary(
                start_date, end_date, timezone=timezone, search=search, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CrmReportingWithRawResponse:
        return self._with_raw_response


class AsyncCrmReporting:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCrmReportingWithRawResponse(client, server, auth)

    async def get_crm_reporting_list_pipelines(
        self,
        start_date: Date,
        end_date: Date,
        *,
        timezone: str | None = "UTC",
        search: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PipelinesListResponse:
        """Send a ``GET`` request.

        Args:
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            timezone: Value sent with the request.
            search: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Top Deals: per-pipeline counts, conversion, revenue, and top child account.

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_crm_reporting_list_pipelines(
                start_date,
                end_date,
                timezone=timezone,
                search=search,
                page=page,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def get_crm_reporting_pipelines_summary(
        self,
        start_date: Date,
        end_date: Date,
        *,
        timezone: str | None = "UTC",
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PipelinesSummaryResponse:
        """Send a ``GET`` request.

        Args:
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            timezone: Value sent with the request.
            search: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Top Deals: aggregate summary rolled up across all sync-enabled pipelines.

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_crm_reporting_pipelines_summary(
                start_date, end_date, timezone=timezone, search=search, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCrmReportingWithRawResponse:
        return self._with_raw_response


class CrmReportingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_crm_reporting_list_pipelines(
        self,
        start_date: Date,
        end_date: Date,
        *,
        timezone: str | None = "UTC",
        search: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PipelinesListResponse, GetCrmReportingListPipelinesErrorBody]:
        """Send a ``GET`` request.

        Args:
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            timezone: Value sent with the request.
            search: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/crm-reporting/v1/pipelines"
            ),
            query_params=[
                param[Date]("start_date", start_date),
                param[Date]("end_date", end_date),
                param[str | None]("timezone", timezone),
                param[str | None]("search", search),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[PipelinesListResponse],
            error_mapper=get_crm_reporting_list_pipelines_error_mapper,
            request_options=request_options,
        )

    def get_crm_reporting_pipelines_summary(
        self,
        start_date: Date,
        end_date: Date,
        *,
        timezone: str | None = "UTC",
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PipelinesSummaryResponse, GetCrmReportingPipelinesSummaryErrorBody]:
        """Send a ``GET`` request.

        Args:
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            timezone: Value sent with the request.
            search: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/crm-reporting/v1/pipelines/summary"
            ),
            query_params=[
                param[Date]("start_date", start_date),
                param[Date]("end_date", end_date),
                param[str | None]("timezone", timezone),
                param[str | None]("search", search),
            ],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[PipelinesSummaryResponse],
            error_mapper=get_crm_reporting_pipelines_summary_error_mapper,
            request_options=request_options,
        )


class AsyncCrmReportingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_crm_reporting_list_pipelines(
        self,
        start_date: Date,
        end_date: Date,
        *,
        timezone: str | None = "UTC",
        search: str | None = None,
        page: int | None = 1,
        limit: int | None = 10,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PipelinesListResponse, GetCrmReportingListPipelinesErrorBody]:
        """Send a ``GET`` request.

        Args:
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            timezone: Value sent with the request.
            search: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/crm-reporting/v1/pipelines"
            ),
            query_params=[
                param[Date]("start_date", start_date),
                param[Date]("end_date", end_date),
                param[str | None]("timezone", timezone),
                param[str | None]("search", search),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[PipelinesListResponse],
            error_mapper=get_crm_reporting_list_pipelines_error_mapper,
            request_options=request_options,
        )

    async def get_crm_reporting_pipelines_summary(
        self,
        start_date: Date,
        end_date: Date,
        *,
        timezone: str | None = "UTC",
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PipelinesSummaryResponse, GetCrmReportingPipelinesSummaryErrorBody]:
        """Send a ``GET`` request.

        Args:
            start_date: Value sent with the request.
            end_date: Value sent with the request.
            timezone: Value sent with the request.
            search: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/crm-reporting/v1/pipelines/summary"
            ),
            query_params=[
                param[Date]("start_date", start_date),
                param[Date]("end_date", end_date),
                param[str | None]("timezone", timezone),
                param[str | None]("search", search),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[PipelinesSummaryResponse],
            error_mapper=get_crm_reporting_pipelines_summary_error_mapper,
            request_options=request_options,
        )

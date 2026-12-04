from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.create_campaign_error import CreateCampaignErrorBody, create_campaign_error_mapper
from ..errors.duplicate_campaign_error import DuplicateCampaignErrorBody, duplicate_campaign_error_mapper
from ..errors.list_all_campaigns_error import ListAllCampaignsErrorBody, list_all_campaigns_error_mapper
from ..errors.retrieve_links_associated_campaign_error import (
    RetrieveLinksAssociatedCampaignErrorBody,
    retrieve_links_associated_campaign_error_mapper,
)
from ..models.campaign_request import CampaignRequest, CampaignRequestDict
from ..models.campaign_response import CampaignResponse
from ..models.campaigns_copy_response import CampaignsCopyResponse
from ..models.campaigns_edit_request import CampaignsEditRequest, CampaignsEditRequestDict
from ..models.campaigns_links_response import CampaignsLinksResponse
from ..models.campaigns_response import CampaignsResponse
from ..models.campaigns_response_retrieve_a_campaign import CampaignsResponseRetrieveACampaign
from ..server.server import Server


class Campaigns:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CampaignsWithRawResponse(client, server, auth)

    def create_campaign(
        self,
        *,
        body: CampaignRequest | CampaignRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CampaignResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Campaign400ErrorCreateCampaign | RawError``."""
        return unwrap(self._with_raw_response.create_campaign(body=body, request_options=request_options))

    def duplicate_campaign(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> CampaignsCopyResponse:
        """Send a ``POST`` request.

        Args:
            id_: id of the source campaign
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Any | RawError``."""
        return unwrap(self._with_raw_response.duplicate_campaign(id_, request_options=request_options))

    def edit_campaign(
        self,
        id_: int,
        *,
        body: CampaignsEditRequest | CampaignsEditRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Send a ``PUT`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.edit_campaign(id_, body=body, request_options=request_options))

    def list_all_campaigns(
        self,
        *,
        orders_sdate: str | None = "ASC",
        orders_ldate: str | None = None,
        filters_seriesid: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CampaignsResponse:
        """Send a ``GET`` request.

        Args:
            orders_sdate: Order campaigns by send date
            orders_ldate: Order campaigns by last send date
            filters_seriesid: Filter to return the campaigns from the targeted automationId/seriesIds
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_campaigns(
                orders_sdate=orders_sdate,
                orders_ldate=orders_ldate,
                filters_seriesid=filters_seriesid,
                request_options=request_options,
            ),
        )

    def retrieve_a_campaign(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> CampaignsResponseRetrieveACampaign:
        """Send a ``GET`` request.

        Args:
            id_: ID of campaign to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_campaign(id_, request_options=request_options))

    def retrieve_links_associated_campaign(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> CampaignsLinksResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of campaign to retrieve Links for
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Any | RawError``."""
        return unwrap(self._with_raw_response.retrieve_links_associated_campaign(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> CampaignsWithRawResponse:
        return self._with_raw_response


class AsyncCampaigns:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCampaignsWithRawResponse(client, server, auth)

    async def create_campaign(
        self,
        *,
        body: CampaignRequest | CampaignRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CampaignResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Campaign400ErrorCreateCampaign | RawError``."""
        return unwrap(await self._with_raw_response.create_campaign(body=body, request_options=request_options))

    async def duplicate_campaign(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CampaignsCopyResponse:
        """Send a ``POST`` request.

        Args:
            id_: id of the source campaign
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Any | RawError``."""
        return unwrap(await self._with_raw_response.duplicate_campaign(id_, request_options=request_options))

    async def edit_campaign(
        self,
        id_: int,
        *,
        body: CampaignsEditRequest | CampaignsEditRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Send a ``PUT`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.edit_campaign(id_, body=body, request_options=request_options))

    async def list_all_campaigns(
        self,
        *,
        orders_sdate: str | None = "ASC",
        orders_ldate: str | None = None,
        filters_seriesid: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CampaignsResponse:
        """Send a ``GET`` request.

        Args:
            orders_sdate: Order campaigns by send date
            orders_ldate: Order campaigns by last send date
            filters_seriesid: Filter to return the campaigns from the targeted automationId/seriesIds
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_campaigns(
                orders_sdate=orders_sdate,
                orders_ldate=orders_ldate,
                filters_seriesid=filters_seriesid,
                request_options=request_options,
            ),
        )

    async def retrieve_a_campaign(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CampaignsResponseRetrieveACampaign:
        """Send a ``GET`` request.

        Args:
            id_: ID of campaign to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_campaign(id_, request_options=request_options))

    async def retrieve_links_associated_campaign(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CampaignsLinksResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of campaign to retrieve Links for
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_links_associated_campaign(id_, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCampaignsWithRawResponse:
        return self._with_raw_response


class CampaignsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_campaign(
        self,
        *,
        body: CampaignRequest | CampaignRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CampaignResponse, CreateCampaignErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/campaign"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CampaignRequest | CampaignRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CampaignResponse],
            error_mapper=create_campaign_error_mapper,
            request_options=request_options,
        )

    def duplicate_campaign(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CampaignsCopyResponse, DuplicateCampaignErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: id of the source campaign
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/campaigns/{id}/copy"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CampaignsCopyResponse],
            error_mapper=duplicate_campaign_error_mapper,
            request_options=request_options,
        )

    def edit_campaign(
        self,
        id_: int,
        *,
        body: CampaignsEditRequest | CampaignsEditRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Send a ``PUT`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/campaigns/{id}/edit"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CampaignsEditRequest | CampaignsEditRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_all_campaigns(
        self,
        *,
        orders_sdate: str | None = "ASC",
        orders_ldate: str | None = None,
        filters_seriesid: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CampaignsResponse, ListAllCampaignsErrorBody]:
        """Send a ``GET`` request.

        Args:
            orders_sdate: Order campaigns by send date
            orders_ldate: Order campaigns by last send date
            filters_seriesid: Filter to return the campaigns from the targeted automationId/seriesIds
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/campaigns"),
            query_params=[
                param[str | None]("orders[sdate]", orders_sdate),
                param[str | None]("orders[ldate]", orders_ldate),
                param[int | None]("filters[seriesid]", filters_seriesid),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CampaignsResponse],
            error_mapper=list_all_campaigns_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_campaign(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CampaignsResponseRetrieveACampaign, RawError]:
        """Send a ``GET`` request.

        Args:
            id_: ID of campaign to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/campaigns/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CampaignsResponseRetrieveACampaign],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def retrieve_links_associated_campaign(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CampaignsLinksResponse, RetrieveLinksAssociatedCampaignErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of campaign to retrieve Links for
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/campaigns/{id}/links"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CampaignsLinksResponse],
            error_mapper=retrieve_links_associated_campaign_error_mapper,
            request_options=request_options,
        )


class AsyncCampaignsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_campaign(
        self,
        *,
        body: CampaignRequest | CampaignRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CampaignResponse, CreateCampaignErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/campaign"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CampaignRequest | CampaignRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CampaignResponse],
            error_mapper=create_campaign_error_mapper,
            request_options=request_options,
        )

    async def duplicate_campaign(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CampaignsCopyResponse, DuplicateCampaignErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: id of the source campaign
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/campaigns/{id}/copy"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CampaignsCopyResponse],
            error_mapper=duplicate_campaign_error_mapper,
            request_options=request_options,
        )

    async def edit_campaign(
        self,
        id_: int,
        *,
        body: CampaignsEditRequest | CampaignsEditRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Send a ``PUT`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/campaigns/{id}/edit"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CampaignsEditRequest | CampaignsEditRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_all_campaigns(
        self,
        *,
        orders_sdate: str | None = "ASC",
        orders_ldate: str | None = None,
        filters_seriesid: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CampaignsResponse, ListAllCampaignsErrorBody]:
        """Send a ``GET`` request.

        Args:
            orders_sdate: Order campaigns by send date
            orders_ldate: Order campaigns by last send date
            filters_seriesid: Filter to return the campaigns from the targeted automationId/seriesIds
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/campaigns"),
            query_params=[
                param[str | None]("orders[sdate]", orders_sdate),
                param[str | None]("orders[ldate]", orders_ldate),
                param[int | None]("filters[seriesid]", filters_seriesid),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CampaignsResponse],
            error_mapper=list_all_campaigns_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_campaign(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CampaignsResponseRetrieveACampaign, RawError]:
        """Send a ``GET`` request.

        Args:
            id_: ID of campaign to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/campaigns/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CampaignsResponseRetrieveACampaign],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def retrieve_links_associated_campaign(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CampaignsLinksResponse, RetrieveLinksAssociatedCampaignErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of campaign to retrieve Links for
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/campaigns/{id}/links"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CampaignsLinksResponse],
            error_mapper=retrieve_links_associated_campaign_error_mapper,
            request_options=request_options,
        )

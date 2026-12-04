from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_json_decoder,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.unions.template_share_response import TemplateShareResponse
from ..server.server import Server


class TemplateApi:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = TemplateApiWithRawResponse(client, server)

    def create_shareable_campaign_template_link(
        self, *, api_key: str | None = None, id_: int | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> TemplateShareResponse:
        """Create a shareable link to a campaign template

        Args:
            api_key: ActiveCampaign Account API Key
            id_: The id of the campaign template to be shared
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_shareable_campaign_template_link(
                api_key=api_key, id_=id_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TemplateApiWithRawResponse:
        return self._with_raw_response


class AsyncTemplateApi:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncTemplateApiWithRawResponse(client, server)

    async def create_shareable_campaign_template_link(
        self,
        *,
        api_key: str | None = None,
        id_: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TemplateShareResponse:
        """Create a shareable link to a campaign template

        Args:
            api_key: ActiveCampaign Account API Key
            id_: The id of the campaign template to be shared
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_shareable_campaign_template_link(
                api_key=api_key, id_=id_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTemplateApiWithRawResponse:
        return self._with_raw_response


class TemplateApiWithRawResponse(BaseRawResponse[RawClient, Server]):
    def create_shareable_campaign_template_link(
        self, *, api_key: str | None = None, id_: int | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TemplateShareResponse, RawError]:
        """Create a shareable link to a campaign template

        Args:
            api_key: ActiveCampaign Account API Key
            id_: The id of the campaign template to be shared
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_v2_template_api("/template/share"),
            query_params=[param[str | None]("api_key", api_key), param[int | None]("id", id_)],
            decoder=json_decoder[TemplateShareResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTemplateApiWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def create_shareable_campaign_template_link(
        self,
        *,
        api_key: str | None = None,
        id_: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TemplateShareResponse, RawError]:
        """Create a shareable link to a campaign template

        Args:
            api_key: ActiveCampaign Account API Key
            id_: The id of the campaign template to be shared
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_v2_template_api("/template/share"),
            query_params=[param[str | None]("api_key", api_key), param[int | None]("id", id_)],
            decoder=async_json_decoder[TemplateShareResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

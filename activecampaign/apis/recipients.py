from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    async_text_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    text_decoder,
    unwrap,
)
from ..models.enums.filters_deliverability import FiltersDeliverabilityOrStr
from ..models.enums.filters_engagement import FiltersEngagementOrStr
from ..models.enums.order_field import OrderFieldOrStr
from ..models.recipients_response import RecipientsResponse
from ..models.sms_broadcasts_recipients_export_request import (
    SmsBroadcastsRecipientsExportRequest,
    SmsBroadcastsRecipientsExportRequestDict,
)
from ..server.server import Server


class Recipients:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecipientsWithRawResponse(client, server, auth)

    def export_broadcast_recipients(
        self,
        broadcast_id: int,
        body: SmsBroadcastsRecipientsExportRequest | SmsBroadcastsRecipientsExportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Export recipient data as CSV including full contact records

        Args:
            broadcast_id: Broadcast ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Export generated successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.export_broadcast_recipients(broadcast_id, body, request_options=request_options)
        )

    def get_broadcast_recipients(
        self,
        broadcast_id: int,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        filters_deliverability: list[FiltersDeliverabilityOrStr] | None = None,
        filters_engagement: list[FiltersEngagementOrStr] | None = None,
        search: str | None = None,
        order_field: OrderFieldOrStr | None = None,
        offset: int | None = 0,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecipientsResponse:
        """Fetch all contacts who were sent a specific broadcast

        Args:
            broadcast_id: Broadcast ID
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            filters_deliverability: Filter by deliverability status
            filters_engagement: Filter by engagement type
            search: Search contacts by name or phone
            order_field: Order by field
            offset: Offset for pagination
            limit: Number of items to return
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Recipients retrieved successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_broadcast_recipients(
                broadcast_id,
                start_date=start_date,
                end_date=end_date,
                filters_deliverability=filters_deliverability,
                filters_engagement=filters_engagement,
                search=search,
                order_field=order_field,
                offset=offset,
                limit=limit,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> RecipientsWithRawResponse:
        return self._with_raw_response


class AsyncRecipients:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecipientsWithRawResponse(client, server, auth)

    async def export_broadcast_recipients(
        self,
        broadcast_id: int,
        body: SmsBroadcastsRecipientsExportRequest | SmsBroadcastsRecipientsExportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Export recipient data as CSV including full contact records

        Args:
            broadcast_id: Broadcast ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Export generated successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.export_broadcast_recipients(
                broadcast_id, body, request_options=request_options
            ),
        )

    async def get_broadcast_recipients(
        self,
        broadcast_id: int,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        filters_deliverability: list[FiltersDeliverabilityOrStr] | None = None,
        filters_engagement: list[FiltersEngagementOrStr] | None = None,
        search: str | None = None,
        order_field: OrderFieldOrStr | None = None,
        offset: int | None = 0,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecipientsResponse:
        """Fetch all contacts who were sent a specific broadcast

        Args:
            broadcast_id: Broadcast ID
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            filters_deliverability: Filter by deliverability status
            filters_engagement: Filter by engagement type
            search: Search contacts by name or phone
            order_field: Order by field
            offset: Offset for pagination
            limit: Number of items to return
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Recipients retrieved successfully

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_broadcast_recipients(
                broadcast_id,
                start_date=start_date,
                end_date=end_date,
                filters_deliverability=filters_deliverability,
                filters_engagement=filters_engagement,
                search=search,
                order_field=order_field,
                offset=offset,
                limit=limit,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecipientsWithRawResponse:
        return self._with_raw_response


class RecipientsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def export_broadcast_recipients(
        self,
        broadcast_id: int,
        body: SmsBroadcastsRecipientsExportRequest | SmsBroadcastsRecipientsExportRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RawError]:
        """Export recipient data as CSV including full contact records

        Args:
            broadcast_id: Broadcast ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sms/broadcasts/{broadcastId}/recipients/export"),
            path_params=[param[int]("broadcastId", broadcast_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SmsBroadcastsRecipientsExportRequest | SmsBroadcastsRecipientsExportRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=text_decoder[str],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_broadcast_recipients(
        self,
        broadcast_id: int,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        filters_deliverability: list[FiltersDeliverabilityOrStr] | None = None,
        filters_engagement: list[FiltersEngagementOrStr] | None = None,
        search: str | None = None,
        order_field: OrderFieldOrStr | None = None,
        offset: int | None = 0,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecipientsResponse, RawError]:
        """Fetch all contacts who were sent a specific broadcast

        Args:
            broadcast_id: Broadcast ID
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            filters_deliverability: Filter by deliverability status
            filters_engagement: Filter by engagement type
            search: Search contacts by name or phone
            order_field: Order by field
            offset: Offset for pagination
            limit: Number of items to return
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/broadcasts/{broadcastId}/recipients"),
            path_params=[param[int]("broadcastId", broadcast_id)],
            query_params=[
                param[Date | None]("start_date", start_date),
                param[Date | None]("end_date", end_date),
                param[list[FiltersDeliverabilityOrStr] | None]("filters[deliverability][]", filters_deliverability),
                param[list[FiltersEngagementOrStr] | None]("filters[engagement][]", filters_engagement),
                param[str | None]("search", search),
                param[OrderFieldOrStr | None]("order[field]", order_field),
                param[int | None]("offset", offset),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[RecipientsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncRecipientsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def export_broadcast_recipients(
        self,
        broadcast_id: int,
        body: SmsBroadcastsRecipientsExportRequest | SmsBroadcastsRecipientsExportRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RawError]:
        """Export recipient data as CSV including full contact records

        Args:
            broadcast_id: Broadcast ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sms/broadcasts/{broadcastId}/recipients/export"),
            path_params=[param[int]("broadcastId", broadcast_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SmsBroadcastsRecipientsExportRequest | SmsBroadcastsRecipientsExportRequestDict](body),
            auth_scheme=self._auth.sec0,
            decoder=async_text_decoder[str],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_broadcast_recipients(
        self,
        broadcast_id: int,
        *,
        start_date: Date | None = None,
        end_date: Date | None = None,
        filters_deliverability: list[FiltersDeliverabilityOrStr] | None = None,
        filters_engagement: list[FiltersEngagementOrStr] | None = None,
        search: str | None = None,
        order_field: OrderFieldOrStr | None = None,
        offset: int | None = 0,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecipientsResponse, RawError]:
        """Fetch all contacts who were sent a specific broadcast

        Args:
            broadcast_id: Broadcast ID
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            filters_deliverability: Filter by deliverability status
            filters_engagement: Filter by engagement type
            search: Search contacts by name or phone
            order_field: Order by field
            offset: Offset for pagination
            limit: Number of items to return
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/sms/broadcasts/{broadcastId}/recipients"),
            path_params=[param[int]("broadcastId", broadcast_id)],
            query_params=[
                param[Date | None]("start_date", start_date),
                param[Date | None]("end_date", end_date),
                param[list[FiltersDeliverabilityOrStr] | None]("filters[deliverability][]", filters_deliverability),
                param[list[FiltersEngagementOrStr] | None]("filters[engagement][]", filters_engagement),
                param[str | None]("search", search),
                param[OrderFieldOrStr | None]("order[field]", order_field),
                param[int | None]("offset", offset),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[RecipientsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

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
    param,
    unwrap,
)
from ..errors.get_automations1_error import GetAutomations1ErrorBody, get_automations1_error_mapper
from ..errors.get_automations_by_id_error import GetAutomationsByIdErrorBody, get_automations_by_id_error_mapper
from ..errors.list_all_automations_error import ListAllAutomationsErrorBody, list_all_automations_error_mapper
from ..models.automations_response import AutomationsResponse
from ..models.automations_response_get_automations_by_id import AutomationsResponseGetAutomationsById
from ..server.server import Server


class Automations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AutomationsWithRawResponse(client, server, auth)

    def get_automations_by_id(
        self, *, id_: str = "ID of the automation to be retrieved", request_options: RequestOptionsOrDict | None = None
    ) -> AutomationsResponseGetAutomationsById:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_automations_by_id(id_=id_, request_options=request_options))

    def get_automations_1(
        self,
        *,
        automation_id: str = "Id of the automation to be retrieved",
        request_options: RequestOptionsOrDict | None = None,
    ) -> AutomationsResponse:
        """Send a ``GET`` request.

        Args:
            automation_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.get_automations_1(automation_id=automation_id, request_options=request_options)
        )

    def list_all_automations(self, *, request_options: RequestOptionsOrDict | None = None) -> AutomationsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.list_all_automations(request_options=request_options))

    @property
    def with_raw_response(self) -> AutomationsWithRawResponse:
        return self._with_raw_response


class AsyncAutomations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAutomationsWithRawResponse(client, server, auth)

    async def get_automations_by_id(
        self,
        *,
        id_: str = "ID of the automation to be retrieved",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AutomationsResponseGetAutomationsById:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_automations_by_id(id_=id_, request_options=request_options))

    async def get_automations_1(
        self,
        *,
        automation_id: str = "Id of the automation to be retrieved",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AutomationsResponse:
        """Send a ``GET`` request.

        Args:
            automation_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.get_automations_1(
                automation_id=automation_id, request_options=request_options
            ),
        )

    async def list_all_automations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AutomationsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.list_all_automations(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAutomationsWithRawResponse:
        return self._with_raw_response


class AutomationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_automations_by_id(
        self, *, id_: str = "ID of the automation to be retrieved", request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AutomationsResponseGetAutomationsById, GetAutomationsByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/automations/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AutomationsResponseGetAutomationsById],
            error_mapper=get_automations_by_id_error_mapper,
            request_options=request_options,
        )

    def get_automations_1(
        self,
        *,
        automation_id: str = "Id of the automation to be retrieved",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AutomationsResponse, GetAutomations1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            automation_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/automations/{automationId}"),
            path_params=[param[str]("automationId", automation_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AutomationsResponse],
            error_mapper=get_automations1_error_mapper,
            request_options=request_options,
        )

    def list_all_automations(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AutomationsResponse, ListAllAutomationsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/automations"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AutomationsResponse],
            error_mapper=list_all_automations_error_mapper,
            request_options=request_options,
        )


class AsyncAutomationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_automations_by_id(
        self,
        *,
        id_: str = "ID of the automation to be retrieved",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AutomationsResponseGetAutomationsById, GetAutomationsByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/automations/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AutomationsResponseGetAutomationsById],
            error_mapper=get_automations_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_automations_1(
        self,
        *,
        automation_id: str = "Id of the automation to be retrieved",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AutomationsResponse, GetAutomations1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            automation_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/automations/{automationId}"),
            path_params=[param[str]("automationId", automation_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AutomationsResponse],
            error_mapper=get_automations1_error_mapper,
            request_options=request_options,
        )

    async def list_all_automations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AutomationsResponse, ListAllAutomationsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/automations"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AutomationsResponse],
            error_mapper=list_all_automations_error_mapper,
            request_options=request_options,
        )

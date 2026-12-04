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
    async_json_decoder,
    form_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.enums.flow_execution_create_request_execute_for_enum import FlowExecutionCreateRequestExecuteForEnumOrStr
from ..models.flow_execution_contact_read_detail import FlowExecutionContactReadDetail
from ..models.flow_execution_edit import FlowExecutionEdit
from ..models.flow_execution_read_detail import FlowExecutionReadDetail
from ..models.paginated_flow_execution_contact_list_simple_list import PaginatedFlowExecutionContactListSimpleList
from ..models.paginated_flow_execution_list_list import PaginatedFlowExecutionListList
from ..models.patched_contact_edit import PatchedContactEdit, PatchedContactEditDict
from ..server.server import Server


class Flows:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FlowsWithRawResponse(client, server, auth)

    def create_a_flow_execution(
        self,
        id_: UUID,
        execute_for: FlowExecutionCreateRequestExecuteForEnumOrStr,
        contact_list: list[PatchedContactEdit | PatchedContactEditDict],
        *,
        has_priority: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FlowExecutionEdit:
        """Create a Flow Execution of a Flow.

        Args:
            id_: A Flow Id to create a Flow Execution.
            execute_for: * ``LIST`` - LIST
            contact_list: Value sent with the request.
            has_priority: Specify as True if you want this execution to close any other running flows or conversations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``FlowExecutionEdit`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_a_flow_execution(
                id_, execute_for, contact_list, has_priority=has_priority, request_options=request_options
            ),
        )

    def get_flow_execution(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> FlowExecutionReadDetail:
        """Get Flow Execution by Id.

        Args:
            id_: A Flow Execution Id to retrive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``FlowExecutionReadDetail`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_flow_execution(id_, request_options=request_options))

    def get_flow_execution_contact(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> FlowExecutionContactReadDetail:
        """Get Flow Execution Contact by Id.

        Args:
            id_: A Flow Execution Contact Id to Retrive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``FlowExecutionContactReadDetail`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_flow_execution_contact(id_, request_options=request_options))

    def list_flow_execution(
        self,
        *,
        flow: UUID | None = None,
        flow_version: UUID | None = None,
        page: int | None = None,
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedFlowExecutionListList:
        """Lists Flow Executions.

        Args:
            flow: A Flow Id to filter the Flow Executions and only get those from that Flow.
            flow_version: Value sent with the request.
            page: A page number within the paginated result set.
            search: You can search with the ``status``, ``created_by__email`` fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``PaginatedFlowExecutionListList`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_flow_execution(
                flow=flow, flow_version=flow_version, page=page, search=search, request_options=request_options
            ),
        )

    def list_flow_execution_contact(
        self,
        *,
        contact: UUID | None = None,
        execution_steps_step_id: UUID | None = None,
        flow: UUID | None = None,
        flow_execution: UUID | None = None,
        flow_version: UUID | None = None,
        id_: UUID | None = None,
        is_active: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedFlowExecutionContactListSimpleList:
        """Lists Flow Execution Contacts.

        Args:
            contact: A Contact Id to filter the Flow Execution Contacts and only get those from that Contact.
            execution_steps_step_id: Value sent with the request.
            flow: A Flow Id to filter the Flow Execution Contacts and only get those from that Flow.
            flow_execution: A Flow Execution Id to filter the Flow Execution Contacts and only get those from that Flow
                Execution.
            flow_version: Value sent with the request.
            id_: Value sent with the request.
            is_active: A boolean param to filter between active/in progress Flow Execution Contacs. If the parameter is
                omitted it will respond with Flow Execution Contacts with any ``status``.
            page: A page number within the paginated result set.
            page_size: Number of results to return per page.
            search: You can search with the ``contact__phone``, ``contact__first_name``, ``contact__last_name``,
                ``contact__email`` fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``PaginatedFlowExecutionContactListSimpleList`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_flow_execution_contact(
                contact=contact,
                execution_steps_step_id=execution_steps_step_id,
                flow=flow,
                flow_execution=flow_execution,
                flow_version=flow_version,
                id_=id_,
                is_active=is_active,
                page=page,
                page_size=page_size,
                search=search,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> FlowsWithRawResponse:
        return self._with_raw_response


class AsyncFlows:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFlowsWithRawResponse(client, server, auth)

    async def create_a_flow_execution(
        self,
        id_: UUID,
        execute_for: FlowExecutionCreateRequestExecuteForEnumOrStr,
        contact_list: list[PatchedContactEdit | PatchedContactEditDict],
        *,
        has_priority: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FlowExecutionEdit:
        """Create a Flow Execution of a Flow.

        Args:
            id_: A Flow Id to create a Flow Execution.
            execute_for: * ``LIST`` - LIST
            contact_list: Value sent with the request.
            has_priority: Specify as True if you want this execution to close any other running flows or conversations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``FlowExecutionEdit`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_a_flow_execution(
                id_, execute_for, contact_list, has_priority=has_priority, request_options=request_options
            ),
        )

    async def get_flow_execution(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FlowExecutionReadDetail:
        """Get Flow Execution by Id.

        Args:
            id_: A Flow Execution Id to retrive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``FlowExecutionReadDetail`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_flow_execution(id_, request_options=request_options))

    async def get_flow_execution_contact(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FlowExecutionContactReadDetail:
        """Get Flow Execution Contact by Id.

        Args:
            id_: A Flow Execution Contact Id to Retrive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``FlowExecutionContactReadDetail`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_flow_execution_contact(id_, request_options=request_options))

    async def list_flow_execution(
        self,
        *,
        flow: UUID | None = None,
        flow_version: UUID | None = None,
        page: int | None = None,
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedFlowExecutionListList:
        """Lists Flow Executions.

        Args:
            flow: A Flow Id to filter the Flow Executions and only get those from that Flow.
            flow_version: Value sent with the request.
            page: A page number within the paginated result set.
            search: You can search with the ``status``, ``created_by__email`` fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``PaginatedFlowExecutionListList`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_flow_execution(
                flow=flow, flow_version=flow_version, page=page, search=search, request_options=request_options
            ),
        )

    async def list_flow_execution_contact(
        self,
        *,
        contact: UUID | None = None,
        execution_steps_step_id: UUID | None = None,
        flow: UUID | None = None,
        flow_execution: UUID | None = None,
        flow_version: UUID | None = None,
        id_: UUID | None = None,
        is_active: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedFlowExecutionContactListSimpleList:
        """Lists Flow Execution Contacts.

        Args:
            contact: A Contact Id to filter the Flow Execution Contacts and only get those from that Contact.
            execution_steps_step_id: Value sent with the request.
            flow: A Flow Id to filter the Flow Execution Contacts and only get those from that Flow.
            flow_execution: A Flow Execution Id to filter the Flow Execution Contacts and only get those from that Flow
                Execution.
            flow_version: Value sent with the request.
            id_: Value sent with the request.
            is_active: A boolean param to filter between active/in progress Flow Execution Contacs. If the parameter is
                omitted it will respond with Flow Execution Contacts with any ``status``.
            page: A page number within the paginated result set.
            page_size: Number of results to return per page.
            search: You can search with the ``contact__phone``, ``contact__first_name``, ``contact__last_name``,
                ``contact__email`` fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``PaginatedFlowExecutionContactListSimpleList`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_flow_execution_contact(
                contact=contact,
                execution_steps_step_id=execution_steps_step_id,
                flow=flow,
                flow_execution=flow_execution,
                flow_version=flow_version,
                id_=id_,
                is_active=is_active,
                page=page,
                page_size=page_size,
                search=search,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFlowsWithRawResponse:
        return self._with_raw_response


class FlowsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_a_flow_execution(
        self,
        id_: UUID,
        execute_for: FlowExecutionCreateRequestExecuteForEnumOrStr,
        contact_list: list[PatchedContactEdit | PatchedContactEditDict],
        *,
        has_priority: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FlowExecutionEdit, RawError]:
        """Create a Flow Execution of a Flow.

        Args:
            id_: A Flow Id to create a Flow Execution.
            execute_for: * ``LIST`` - LIST
            contact_list: Value sent with the request.
            has_priority: Specify as True if you want this execution to close any other running flows or conversations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_whats_app_conversations_api("/channel/whatsapp/flow/{id}/run"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[FlowExecutionCreateRequestExecuteForEnumOrStr]("execute_for", execute_for),
                param[list[PatchedContactEdit | PatchedContactEditDict]]("contact_list", contact_list),
                param[bool | None]("has_priority", has_priority),
            ),
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[FlowExecutionEdit],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_flow_execution(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FlowExecutionReadDetail, RawError]:
        """Get Flow Execution by Id.

        Args:
            id_: A Flow Execution Id to retrive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api("/channel/whatsapp/flow-execution/{id}"),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[FlowExecutionReadDetail],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_flow_execution_contact(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FlowExecutionContactReadDetail, RawError]:
        """Get Flow Execution Contact by Id.

        Args:
            id_: A Flow Execution Contact Id to Retrive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/flow-execution-contact/{id}"
            ),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[FlowExecutionContactReadDetail],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_flow_execution(
        self,
        *,
        flow: UUID | None = None,
        flow_version: UUID | None = None,
        page: int | None = None,
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedFlowExecutionListList, RawError]:
        """Lists Flow Executions.

        Args:
            flow: A Flow Id to filter the Flow Executions and only get those from that Flow.
            flow_version: Value sent with the request.
            page: A page number within the paginated result set.
            search: You can search with the ``status``, ``created_by__email`` fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api("/channel/whatsapp/flow-execution"),
            query_params=[
                param[UUID | None]("flow", flow),
                param[UUID | None]("flow_version", flow_version),
                param[int | None]("page", page),
                param[str | None]("search", search),
            ],
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[PaginatedFlowExecutionListList],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_flow_execution_contact(
        self,
        *,
        contact: UUID | None = None,
        execution_steps_step_id: UUID | None = None,
        flow: UUID | None = None,
        flow_execution: UUID | None = None,
        flow_version: UUID | None = None,
        id_: UUID | None = None,
        is_active: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedFlowExecutionContactListSimpleList, RawError]:
        """Lists Flow Execution Contacts.

        Args:
            contact: A Contact Id to filter the Flow Execution Contacts and only get those from that Contact.
            execution_steps_step_id: Value sent with the request.
            flow: A Flow Id to filter the Flow Execution Contacts and only get those from that Flow.
            flow_execution: A Flow Execution Id to filter the Flow Execution Contacts and only get those from that Flow
                Execution.
            flow_version: Value sent with the request.
            id_: Value sent with the request.
            is_active: A boolean param to filter between active/in progress Flow Execution Contacs. If the parameter is
                omitted it will respond with Flow Execution Contacts with any ``status``.
            page: A page number within the paginated result set.
            page_size: Number of results to return per page.
            search: You can search with the ``contact__phone``, ``contact__first_name``, ``contact__last_name``,
                ``contact__email`` fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api("/channel/whatsapp/flow-execution-contact"),
            query_params=[
                param[UUID | None]("contact", contact),
                param[UUID | None]("execution_steps__step_id", execution_steps_step_id),
                param[UUID | None]("flow", flow),
                param[UUID | None]("flow_execution", flow_execution),
                param[UUID | None]("flow_version", flow_version),
                param[UUID | None]("id", id_),
                param[bool | None]("is_active", is_active),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[str | None]("search", search),
            ],
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[PaginatedFlowExecutionContactListSimpleList],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncFlowsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_a_flow_execution(
        self,
        id_: UUID,
        execute_for: FlowExecutionCreateRequestExecuteForEnumOrStr,
        contact_list: list[PatchedContactEdit | PatchedContactEditDict],
        *,
        has_priority: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FlowExecutionEdit, RawError]:
        """Create a Flow Execution of a Flow.

        Args:
            id_: A Flow Id to create a Flow Execution.
            execute_for: * ``LIST`` - LIST
            contact_list: Value sent with the request.
            has_priority: Specify as True if you want this execution to close any other running flows or conversations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_whats_app_conversations_api("/channel/whatsapp/flow/{id}/run"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[FlowExecutionCreateRequestExecuteForEnumOrStr]("execute_for", execute_for),
                param[list[PatchedContactEdit | PatchedContactEditDict]]("contact_list", contact_list),
                param[bool | None]("has_priority", has_priority),
            ),
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[FlowExecutionEdit],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_flow_execution(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FlowExecutionReadDetail, RawError]:
        """Get Flow Execution by Id.

        Args:
            id_: A Flow Execution Id to retrive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api("/channel/whatsapp/flow-execution/{id}"),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[FlowExecutionReadDetail],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_flow_execution_contact(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FlowExecutionContactReadDetail, RawError]:
        """Get Flow Execution Contact by Id.

        Args:
            id_: A Flow Execution Contact Id to Retrive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/flow-execution-contact/{id}"
            ),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[FlowExecutionContactReadDetail],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_flow_execution(
        self,
        *,
        flow: UUID | None = None,
        flow_version: UUID | None = None,
        page: int | None = None,
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedFlowExecutionListList, RawError]:
        """Lists Flow Executions.

        Args:
            flow: A Flow Id to filter the Flow Executions and only get those from that Flow.
            flow_version: Value sent with the request.
            page: A page number within the paginated result set.
            search: You can search with the ``status``, ``created_by__email`` fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api("/channel/whatsapp/flow-execution"),
            query_params=[
                param[UUID | None]("flow", flow),
                param[UUID | None]("flow_version", flow_version),
                param[int | None]("page", page),
                param[str | None]("search", search),
            ],
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[PaginatedFlowExecutionListList],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_flow_execution_contact(
        self,
        *,
        contact: UUID | None = None,
        execution_steps_step_id: UUID | None = None,
        flow: UUID | None = None,
        flow_execution: UUID | None = None,
        flow_version: UUID | None = None,
        id_: UUID | None = None,
        is_active: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedFlowExecutionContactListSimpleList, RawError]:
        """Lists Flow Execution Contacts.

        Args:
            contact: A Contact Id to filter the Flow Execution Contacts and only get those from that Contact.
            execution_steps_step_id: Value sent with the request.
            flow: A Flow Id to filter the Flow Execution Contacts and only get those from that Flow.
            flow_execution: A Flow Execution Id to filter the Flow Execution Contacts and only get those from that Flow
                Execution.
            flow_version: Value sent with the request.
            id_: Value sent with the request.
            is_active: A boolean param to filter between active/in progress Flow Execution Contacs. If the parameter is
                omitted it will respond with Flow Execution Contacts with any ``status``.
            page: A page number within the paginated result set.
            page_size: Number of results to return per page.
            search: You can search with the ``contact__phone``, ``contact__first_name``, ``contact__last_name``,
                ``contact__email`` fields.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api("/channel/whatsapp/flow-execution-contact"),
            query_params=[
                param[UUID | None]("contact", contact),
                param[UUID | None]("execution_steps__step_id", execution_steps_step_id),
                param[UUID | None]("flow", flow),
                param[UUID | None]("flow_execution", flow_execution),
                param[UUID | None]("flow_version", flow_version),
                param[UUID | None]("id", id_),
                param[bool | None]("is_active", is_active),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[str | None]("search", search),
            ],
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[PaginatedFlowExecutionContactListSimpleList],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

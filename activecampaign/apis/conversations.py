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
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    form_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.conversation_edit import ConversationEdit
from ..models.conversation_tag import ConversationTag, ConversationTagDict
from ..models.enums.conversation_source_enum import ConversationSourceEnumOrStr
from ..models.enums.conversation_status_enum import ConversationStatusEnumOrStr
from ..models.paginated_conversation_read_simple_list import PaginatedConversationReadSimpleList
from ..models.user_basic_edit import UserBasicEdit, UserBasicEditDict
from ..server.server import Server


class Conversations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConversationsWithRawResponse(client, server, auth)

    def list_conversations(
        self,
        *,
        contact: UUID | None = None,
        page: int | None = None,
        page_size: int | None = None,
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PaginatedConversationReadSimpleList:
        """Lists Conversations.

        Args:
            contact: A Contact Id to filter the Conversations and only get those from that Contact.
            page: A page number within the paginated result set.
            page_size: Number of results to return per page.
            search: A search term.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``PaginatedConversationReadSimpleList`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_conversations(
                contact=contact, page=page, page_size=page_size, search=search, request_options=request_options
            ),
        )

    def partially_update_a_conversation(
        self,
        id_template: UUID,
        *,
        id_: str | None = None,
        contact: UUID | None = None,
        status: ConversationStatusEnumOrStr | None = None,
        assigned: list[UserBasicEdit | UserBasicEditDict] | None = None,
        tags: list[ConversationTag | ConversationTagDict] | None = None,
        created_on: RFC3339DateTime | None = None,
        source: ConversationSourceEnumOrStr | None = None,
        assigned_team: int | None = None,
        channel: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ConversationEdit:
        """Partially update a Conversation

        Args:
            id_template: Value sent with the request.
            id_: The UUID of the Conversation.
            contact: Value sent with the request.
            status: * ``CREATED`` - Created * ``FLOW`` - Flow * ``NEW`` - New * ``IN_PROGRESS`` - In Progress *
                ``RESOLVED`` - Resolved * ``CLOSED`` - Closed
            assigned: The Users assigned to the Conversation.
            tags: The Tags assigned to the Conversation.
            created_on: Value sent with the request.
            source: Value sent with the request.
            assigned_team: The ID of the Team assigned to the Conversation.
            channel: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ConversationEdit`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.partially_update_a_conversation(
                id_template,
                id_=id_,
                contact=contact,
                status=status,
                assigned=assigned,
                tags=tags,
                created_on=created_on,
                source=source,
                assigned_team=assigned_team,
                channel=channel,
                request_options=request_options,
            ),
        )

    def update_a_conversation(
        self,
        id_template: UUID,
        id_: str,
        contact: UUID,
        assigned: list[UserBasicEdit | UserBasicEditDict],
        created_on: RFC3339DateTime,
        source: ConversationSourceEnumOrStr,
        *,
        status: ConversationStatusEnumOrStr | None = None,
        tags: list[ConversationTag | ConversationTagDict] | None = None,
        assigned_team: int | None = None,
        channel: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ConversationEdit:
        """Update a Conversation

        Args:
            id_template: Value sent with the request.
            id_: The UUID of the Conversation.
            contact: Value sent with the request.
            assigned: The Users assigned to the Conversation.
            created_on: Value sent with the request.
            source: Value sent with the request.
            status: * ``CREATED`` - Created * ``FLOW`` - Flow * ``NEW`` - New * ``IN_PROGRESS`` - In Progress *
                ``RESOLVED`` - Resolved * ``CLOSED`` - Closed
            tags: The Tags assigned to the Conversation.
            assigned_team: The ID of the Team assigned to the Conversation.
            channel: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ConversationEdit`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_a_conversation(
                id_template,
                id_,
                contact,
                assigned,
                created_on,
                source,
                status=status,
                tags=tags,
                assigned_team=assigned_team,
                channel=channel,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ConversationsWithRawResponse:
        return self._with_raw_response


class AsyncConversations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConversationsWithRawResponse(client, server, auth)

    async def list_conversations(
        self,
        *,
        contact: UUID | None = None,
        page: int | None = None,
        page_size: int | None = None,
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PaginatedConversationReadSimpleList:
        """Lists Conversations.

        Args:
            contact: A Contact Id to filter the Conversations and only get those from that Contact.
            page: A page number within the paginated result set.
            page_size: Number of results to return per page.
            search: A search term.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``PaginatedConversationReadSimpleList`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_conversations(
                contact=contact, page=page, page_size=page_size, search=search, request_options=request_options
            ),
        )

    async def partially_update_a_conversation(
        self,
        id_template: UUID,
        *,
        id_: str | None = None,
        contact: UUID | None = None,
        status: ConversationStatusEnumOrStr | None = None,
        assigned: list[UserBasicEdit | UserBasicEditDict] | None = None,
        tags: list[ConversationTag | ConversationTagDict] | None = None,
        created_on: RFC3339DateTime | None = None,
        source: ConversationSourceEnumOrStr | None = None,
        assigned_team: int | None = None,
        channel: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ConversationEdit:
        """Partially update a Conversation

        Args:
            id_template: Value sent with the request.
            id_: The UUID of the Conversation.
            contact: Value sent with the request.
            status: * ``CREATED`` - Created * ``FLOW`` - Flow * ``NEW`` - New * ``IN_PROGRESS`` - In Progress *
                ``RESOLVED`` - Resolved * ``CLOSED`` - Closed
            assigned: The Users assigned to the Conversation.
            tags: The Tags assigned to the Conversation.
            created_on: Value sent with the request.
            source: Value sent with the request.
            assigned_team: The ID of the Team assigned to the Conversation.
            channel: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ConversationEdit`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.partially_update_a_conversation(
                id_template,
                id_=id_,
                contact=contact,
                status=status,
                assigned=assigned,
                tags=tags,
                created_on=created_on,
                source=source,
                assigned_team=assigned_team,
                channel=channel,
                request_options=request_options,
            ),
        )

    async def update_a_conversation(
        self,
        id_template: UUID,
        id_: str,
        contact: UUID,
        assigned: list[UserBasicEdit | UserBasicEditDict],
        created_on: RFC3339DateTime,
        source: ConversationSourceEnumOrStr,
        *,
        status: ConversationStatusEnumOrStr | None = None,
        tags: list[ConversationTag | ConversationTagDict] | None = None,
        assigned_team: int | None = None,
        channel: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ConversationEdit:
        """Update a Conversation

        Args:
            id_template: Value sent with the request.
            id_: The UUID of the Conversation.
            contact: Value sent with the request.
            assigned: The Users assigned to the Conversation.
            created_on: Value sent with the request.
            source: Value sent with the request.
            status: * ``CREATED`` - Created * ``FLOW`` - Flow * ``NEW`` - New * ``IN_PROGRESS`` - In Progress *
                ``RESOLVED`` - Resolved * ``CLOSED`` - Closed
            tags: The Tags assigned to the Conversation.
            assigned_team: The ID of the Team assigned to the Conversation.
            channel: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deserialized ``ConversationEdit`` response.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_conversation(
                id_template,
                id_,
                contact,
                assigned,
                created_on,
                source,
                status=status,
                tags=tags,
                assigned_team=assigned_team,
                channel=channel,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConversationsWithRawResponse:
        return self._with_raw_response


class ConversationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_conversations(
        self,
        *,
        contact: UUID | None = None,
        page: int | None = None,
        page_size: int | None = None,
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedConversationReadSimpleList, RawError]:
        """Lists Conversations.

        Args:
            contact: A Contact Id to filter the Conversations and only get those from that Contact.
            page: A page number within the paginated result set.
            page_size: Number of results to return per page.
            search: A search term.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api("/channel/whatsapp/inbox/conversation"),
            query_params=[
                param[UUID | None]("contact", contact),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[str | None]("search", search),
            ],
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[PaginatedConversationReadSimpleList],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def partially_update_a_conversation(
        self,
        id_template: UUID,
        *,
        id_: str | None = None,
        contact: UUID | None = None,
        status: ConversationStatusEnumOrStr | None = None,
        assigned: list[UserBasicEdit | UserBasicEditDict] | None = None,
        tags: list[ConversationTag | ConversationTagDict] | None = None,
        created_on: RFC3339DateTime | None = None,
        source: ConversationSourceEnumOrStr | None = None,
        assigned_team: int | None = None,
        channel: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ConversationEdit, RawError]:
        """Partially update a Conversation

        Args:
            id_template: Value sent with the request.
            id_: The UUID of the Conversation.
            contact: Value sent with the request.
            status: * ``CREATED`` - Created * ``FLOW`` - Flow * ``NEW`` - New * ``IN_PROGRESS`` - In Progress *
                ``RESOLVED`` - Resolved * ``CLOSED`` - Closed
            assigned: The Users assigned to the Conversation.
            tags: The Tags assigned to the Conversation.
            created_on: Value sent with the request.
            source: Value sent with the request.
            assigned_team: The ID of the Team assigned to the Conversation.
            channel: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/inbox/conversation/{id}/update"
            ),
            path_params=[param[UUID]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[UUID | None]("contact", contact),
                param[ConversationStatusEnumOrStr | None]("status", status),
                param[list[UserBasicEdit | UserBasicEditDict] | None]("assigned", assigned),
                param[list[ConversationTag | ConversationTagDict] | None]("tags", tags),
                param[RFC3339DateTime | None]("created_on", created_on),
                param[ConversationSourceEnumOrStr | None]("source", source),
                param[int | None]("assigned_team", assigned_team),
                param[int | None]("channel", channel),
            ),
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[ConversationEdit],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_a_conversation(
        self,
        id_template: UUID,
        id_: str,
        contact: UUID,
        assigned: list[UserBasicEdit | UserBasicEditDict],
        created_on: RFC3339DateTime,
        source: ConversationSourceEnumOrStr,
        *,
        status: ConversationStatusEnumOrStr | None = None,
        tags: list[ConversationTag | ConversationTagDict] | None = None,
        assigned_team: int | None = None,
        channel: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ConversationEdit, RawError]:
        """Update a Conversation

        Args:
            id_template: Value sent with the request.
            id_: The UUID of the Conversation.
            contact: Value sent with the request.
            assigned: The Users assigned to the Conversation.
            created_on: Value sent with the request.
            source: Value sent with the request.
            status: * ``CREATED`` - Created * ``FLOW`` - Flow * ``NEW`` - New * ``IN_PROGRESS`` - In Progress *
                ``RESOLVED`` - Resolved * ``CLOSED`` - Closed
            tags: The Tags assigned to the Conversation.
            assigned_team: The ID of the Team assigned to the Conversation.
            channel: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/inbox/conversation/{id}/update"
            ),
            path_params=[param[UUID]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("id", id_),
                param[UUID]("contact", contact),
                param[list[UserBasicEdit | UserBasicEditDict]]("assigned", assigned),
                param[RFC3339DateTime]("created_on", created_on),
                param[ConversationSourceEnumOrStr]("source", source),
                param[ConversationStatusEnumOrStr | None]("status", status),
                param[list[ConversationTag | ConversationTagDict] | None]("tags", tags),
                param[int | None]("assigned_team", assigned_team),
                param[int | None]("channel", channel),
            ),
            auth_scheme=self._auth.token_auth,
            decoder=json_decoder[ConversationEdit],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncConversationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_conversations(
        self,
        *,
        contact: UUID | None = None,
        page: int | None = None,
        page_size: int | None = None,
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PaginatedConversationReadSimpleList, RawError]:
        """Lists Conversations.

        Args:
            contact: A Contact Id to filter the Conversations and only get those from that Contact.
            page: A page number within the paginated result set.
            page_size: Number of results to return per page.
            search: A search term.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_whats_app_conversations_api("/channel/whatsapp/inbox/conversation"),
            query_params=[
                param[UUID | None]("contact", contact),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[str | None]("search", search),
            ],
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[PaginatedConversationReadSimpleList],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def partially_update_a_conversation(
        self,
        id_template: UUID,
        *,
        id_: str | None = None,
        contact: UUID | None = None,
        status: ConversationStatusEnumOrStr | None = None,
        assigned: list[UserBasicEdit | UserBasicEditDict] | None = None,
        tags: list[ConversationTag | ConversationTagDict] | None = None,
        created_on: RFC3339DateTime | None = None,
        source: ConversationSourceEnumOrStr | None = None,
        assigned_team: int | None = None,
        channel: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ConversationEdit, RawError]:
        """Partially update a Conversation

        Args:
            id_template: Value sent with the request.
            id_: The UUID of the Conversation.
            contact: Value sent with the request.
            status: * ``CREATED`` - Created * ``FLOW`` - Flow * ``NEW`` - New * ``IN_PROGRESS`` - In Progress *
                ``RESOLVED`` - Resolved * ``CLOSED`` - Closed
            assigned: The Users assigned to the Conversation.
            tags: The Tags assigned to the Conversation.
            created_on: Value sent with the request.
            source: Value sent with the request.
            assigned_team: The ID of the Team assigned to the Conversation.
            channel: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/inbox/conversation/{id}/update"
            ),
            path_params=[param[UUID]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[UUID | None]("contact", contact),
                param[ConversationStatusEnumOrStr | None]("status", status),
                param[list[UserBasicEdit | UserBasicEditDict] | None]("assigned", assigned),
                param[list[ConversationTag | ConversationTagDict] | None]("tags", tags),
                param[RFC3339DateTime | None]("created_on", created_on),
                param[ConversationSourceEnumOrStr | None]("source", source),
                param[int | None]("assigned_team", assigned_team),
                param[int | None]("channel", channel),
            ),
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[ConversationEdit],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_a_conversation(
        self,
        id_template: UUID,
        id_: str,
        contact: UUID,
        assigned: list[UserBasicEdit | UserBasicEditDict],
        created_on: RFC3339DateTime,
        source: ConversationSourceEnumOrStr,
        *,
        status: ConversationStatusEnumOrStr | None = None,
        tags: list[ConversationTag | ConversationTagDict] | None = None,
        assigned_team: int | None = None,
        channel: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ConversationEdit, RawError]:
        """Update a Conversation

        Args:
            id_template: Value sent with the request.
            id_: The UUID of the Conversation.
            contact: Value sent with the request.
            assigned: The Users assigned to the Conversation.
            created_on: Value sent with the request.
            source: Value sent with the request.
            status: * ``CREATED`` - Created * ``FLOW`` - Flow * ``NEW`` - New * ``IN_PROGRESS`` - In Progress *
                ``RESOLVED`` - Resolved * ``CLOSED`` - Closed
            tags: The Tags assigned to the Conversation.
            assigned_team: The ID of the Team assigned to the Conversation.
            channel: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_whats_app_conversations_api(
                "/channel/whatsapp/inbox/conversation/{id}/update"
            ),
            path_params=[param[UUID]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("id", id_),
                param[UUID]("contact", contact),
                param[list[UserBasicEdit | UserBasicEditDict]]("assigned", assigned),
                param[RFC3339DateTime]("created_on", created_on),
                param[ConversationSourceEnumOrStr]("source", source),
                param[ConversationStatusEnumOrStr | None]("status", status),
                param[list[ConversationTag | ConversationTagDict] | None]("tags", tags),
                param[int | None]("assigned_team", assigned_team),
                param[int | None]("channel", channel),
            ),
            auth_scheme=self._auth.token_auth,
            decoder=async_json_decoder[ConversationEdit],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

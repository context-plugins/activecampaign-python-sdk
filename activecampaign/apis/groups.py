from __future__ import annotations

from typing import Any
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
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.add_custom_field_to_field_group_error import (
    AddCustomFieldToFieldGroupErrorBody,
    add_custom_field_to_field_group_error_mapper,
)
from ..errors.create_a_custom_field_group_error import (
    CreateACustomFieldGroupErrorBody,
    create_a_custom_field_group_error_mapper,
)
from ..errors.delete_a_group1_error import DeleteAGroup1ErrorBody, delete_a_group1_error_mapper
from ..errors.delete_custom_field_field_group_error import (
    DeleteCustomFieldFieldGroupErrorBody,
    delete_custom_field_field_group_error_mapper,
)
from ..errors.get_all_custom_field_groups_error import (
    GetAllCustomFieldGroupsErrorBody,
    get_all_custom_field_groups_error_mapper,
)
from ..errors.get_custom_field_to_field_group_error import (
    GetCustomFieldToFieldGroupErrorBody,
    get_custom_field_to_field_group_error_mapper,
)
from ..errors.retrieve_a_group_error import RetrieveAGroupErrorBody, retrieve_a_group_error_mapper
from ..errors.update_a_group_error import UpdateAGroupErrorBody, update_a_group_error_mapper
from ..errors.update_custom_field_field_group_error import (
    UpdateCustomFieldFieldGroupErrorBody,
    update_custom_field_field_group_error_mapper,
)
from ..models.group_definitions_request import GroupDefinitionsRequest, GroupDefinitionsRequestDict
from ..models.group_definitions_response import GroupDefinitionsResponse
from ..models.group_limits_response import GroupLimitsResponse
from ..models.group_members_request import GroupMembersRequest, GroupMembersRequestDict
from ..models.group_members_request_update_custom_field_field_group import (
    GroupMembersRequestUpdateCustomFieldFieldGroup,
    GroupMembersRequestUpdateCustomFieldFieldGroupDict,
)
from ..models.group_members_response import GroupMembersResponse
from ..models.group_members_response_get_all_custom_field_groups import GroupMembersResponseGetAllCustomFieldGroups
from ..models.group_members_response_get_custom_field_to_field_group import (
    GroupMembersResponseGetCustomFieldToFieldGroup,
)
from ..models.groups_request import GroupsRequest, GroupsRequestDict
from ..models.groups_request_update_a_group import GroupsRequestUpdateAGroup, GroupsRequestUpdateAGroupDict
from ..models.groups_response import GroupsResponse
from ..models.groups_response_list_all_groups import GroupsResponseListAllGroups
from ..models.groups_response_retrieve_a_group import GroupsResponseRetrieveAGroup
from ..server.server import Server


class Groups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GroupsWithRawResponse(client, server, auth)

    def add_custom_field_to_field_group(
        self,
        *,
        body: GroupMembersRequest | GroupMembersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GroupMembersResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 404 422 ``error`` is ``GroupMembers403ErrorModel | GroupMembers404ErrorModel |
                GroupMembers422ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.add_custom_field_to_field_group(body=body, request_options=request_options)
        )

    def create_a_custom_field_group(
        self,
        *,
        group_definition_label: str | None = None,
        group_definition_ordernum: int | None = None,
        group_definition_group_type: int | None = None,
        body: GroupDefinitionsRequest | GroupDefinitionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GroupDefinitionsResponse:
        """Create a Custom Field Group

        Args:
            group_definition_label: Field Group Name
            group_definition_ordernum: The order the custom field group will be shown
            group_definition_group_type: The group type (see note)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.create_a_custom_field_group(
                group_definition_label=group_definition_label,
                group_definition_ordernum=group_definition_ordernum,
                group_definition_group_type=group_definition_group_type,
                body=body,
                request_options=request_options,
            ),
        )

    def create_a_new_group(
        self,
        *,
        body: GroupsRequest | GroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GroupsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_a_new_group(body=body, request_options=request_options))

    def delete_a_group_1(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the group to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.delete_a_group_1(id_, request_options=request_options))

    def delete_custom_field_field_group(
        self, group_id: str, *, body: Any | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            group_id: Group ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``GroupMembers404ErrorWithErrorsModel | RawError``."""
        return unwrap(
            self._with_raw_response.delete_custom_field_field_group(
                group_id, body=body, request_options=request_options
            ),
        )

    def get_all_custom_field_groups(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GroupMembersResponseGetAllCustomFieldGroups:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_all_custom_field_groups(request_options=request_options))

    def get_custom_field_to_field_group(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GroupMembersResponseGetCustomFieldToFieldGroup:
        """Send a ``GET`` request.

        Args:
            group_id: Group ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``GroupMembers404ErrorWithErrorsModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_custom_field_to_field_group(group_id, request_options=request_options)
        )

    def list_all_group_limits(self, *, request_options: RequestOptionsOrDict | None = None) -> GroupLimitsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_all_group_limits(request_options=request_options))

    def list_all_groups(self, *, request_options: RequestOptionsOrDict | None = None) -> GroupsResponseListAllGroups:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_all_groups(request_options=request_options))

    def retrieve_a_group(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GroupsResponseRetrieveAGroup:
        """Send a ``GET`` request.

        Args:
            id_: ID of the group to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Groups403ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_group(id_, request_options=request_options))

    def update_a_group(
        self,
        id_: int,
        *,
        body: GroupsRequestUpdateAGroup | GroupsRequestUpdateAGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GroupsResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the group to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Groups403ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.update_a_group(id_, body=body, request_options=request_options))

    def update_custom_field_field_group(
        self,
        group_id: str,
        *,
        body: (
            GroupMembersRequestUpdateCustomFieldFieldGroup | GroupMembersRequestUpdateCustomFieldFieldGroupDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GroupMembersResponse:
        """Send a ``PUT`` request.

        Args:
            group_id: Field group ID (see notes)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 404 422 ``error`` is ``GroupMembers403ErrorModel | GroupMembers404ErrorModel |
                GroupMembers422ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.update_custom_field_field_group(
                group_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> GroupsWithRawResponse:
        return self._with_raw_response


class AsyncGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGroupsWithRawResponse(client, server, auth)

    async def add_custom_field_to_field_group(
        self,
        *,
        body: GroupMembersRequest | GroupMembersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GroupMembersResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 404 422 ``error`` is ``GroupMembers403ErrorModel | GroupMembers404ErrorModel |
                GroupMembers422ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.add_custom_field_to_field_group(body=body, request_options=request_options)
        )

    async def create_a_custom_field_group(
        self,
        *,
        group_definition_label: str | None = None,
        group_definition_ordernum: int | None = None,
        group_definition_group_type: int | None = None,
        body: GroupDefinitionsRequest | GroupDefinitionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GroupDefinitionsResponse:
        """Create a Custom Field Group

        Args:
            group_definition_label: Field Group Name
            group_definition_ordernum: The order the custom field group will be shown
            group_definition_group_type: The group type (see note)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.create_a_custom_field_group(
                group_definition_label=group_definition_label,
                group_definition_ordernum=group_definition_ordernum,
                group_definition_group_type=group_definition_group_type,
                body=body,
                request_options=request_options,
            ),
        )

    async def create_a_new_group(
        self,
        *,
        body: GroupsRequest | GroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GroupsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_a_new_group(body=body, request_options=request_options))

    async def delete_a_group_1(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the group to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_group_1(id_, request_options=request_options))

    async def delete_custom_field_field_group(
        self, group_id: str, *, body: Any | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            group_id: Group ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``GroupMembers404ErrorWithErrorsModel | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_custom_field_field_group(
                group_id, body=body, request_options=request_options
            ),
        )

    async def get_all_custom_field_groups(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GroupMembersResponseGetAllCustomFieldGroups:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_all_custom_field_groups(request_options=request_options))

    async def get_custom_field_to_field_group(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GroupMembersResponseGetCustomFieldToFieldGroup:
        """Send a ``GET`` request.

        Args:
            group_id: Group ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``GroupMembers404ErrorWithErrorsModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_custom_field_to_field_group(group_id, request_options=request_options)
        )

    async def list_all_group_limits(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GroupLimitsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_all_group_limits(request_options=request_options))

    async def list_all_groups(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GroupsResponseListAllGroups:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_all_groups(request_options=request_options))

    async def retrieve_a_group(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GroupsResponseRetrieveAGroup:
        """Send a ``GET`` request.

        Args:
            id_: ID of the group to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Groups403ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_group(id_, request_options=request_options))

    async def update_a_group(
        self,
        id_: int,
        *,
        body: GroupsRequestUpdateAGroup | GroupsRequestUpdateAGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GroupsResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the group to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Groups403ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.update_a_group(id_, body=body, request_options=request_options))

    async def update_custom_field_field_group(
        self,
        group_id: str,
        *,
        body: (
            GroupMembersRequestUpdateCustomFieldFieldGroup | GroupMembersRequestUpdateCustomFieldFieldGroupDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GroupMembersResponse:
        """Send a ``PUT`` request.

        Args:
            group_id: Field group ID (see notes)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 404 422 ``error`` is ``GroupMembers403ErrorModel | GroupMembers404ErrorModel |
                GroupMembers422ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.update_custom_field_field_group(
                group_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGroupsWithRawResponse:
        return self._with_raw_response


class GroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_custom_field_to_field_group(
        self,
        *,
        body: GroupMembersRequest | GroupMembersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupMembersResponse, AddCustomFieldToFieldGroupErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/groupMembers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupMembersRequest | GroupMembersRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[GroupMembersResponse],
            error_mapper=add_custom_field_to_field_group_error_mapper,
            request_options=request_options,
        )

    def create_a_custom_field_group(
        self,
        *,
        group_definition_label: str | None = None,
        group_definition_ordernum: int | None = None,
        group_definition_group_type: int | None = None,
        body: GroupDefinitionsRequest | GroupDefinitionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupDefinitionsResponse, CreateACustomFieldGroupErrorBody]:
        """Create a Custom Field Group

        Args:
            group_definition_label: Field Group Name
            group_definition_ordernum: The order the custom field group will be shown
            group_definition_group_type: The group type (see note)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/groupDefinitions"),
            query_params=[
                param[str | None]("groupDefinition.label", group_definition_label),
                param[int | None]("groupDefinition.ordernum", group_definition_ordernum),
                param[int | None]("groupDefinition.groupType", group_definition_group_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupDefinitionsRequest | GroupDefinitionsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[GroupDefinitionsResponse],
            error_mapper=create_a_custom_field_group_error_mapper,
            request_options=request_options,
        )

    def create_a_new_group(
        self,
        *,
        body: GroupsRequest | GroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupsResponse, RawError]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsRequest | GroupsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[GroupsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_a_group_1(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAGroup1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the group to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/groups/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_a_group1_error_mapper,
            request_options=request_options,
        )

    def delete_custom_field_field_group(
        self, group_id: str, *, body: Any | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomFieldFieldGroupErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            group_id: Group ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/groupMembers/{groupID}"),
            path_params=[param[str]("groupID", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Any | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_custom_field_field_group_error_mapper,
            request_options=request_options,
        )

    def get_all_custom_field_groups(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GroupMembersResponseGetAllCustomFieldGroups, GetAllCustomFieldGroupsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groupMembers"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[GroupMembersResponseGetAllCustomFieldGroups],
            error_mapper=get_all_custom_field_groups_error_mapper,
            request_options=request_options,
        )

    def get_custom_field_to_field_group(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GroupMembersResponseGetCustomFieldToFieldGroup, GetCustomFieldToFieldGroupErrorBody]:
        """Send a ``GET`` request.

        Args:
            group_id: Group ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groupMembers/{groupID}"),
            path_params=[param[str]("groupID", group_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[GroupMembersResponseGetCustomFieldToFieldGroup],
            error_mapper=get_custom_field_to_field_group_error_mapper,
            request_options=request_options,
        )

    def list_all_group_limits(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GroupLimitsResponse, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groupLimits"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[GroupLimitsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_all_groups(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GroupsResponseListAllGroups, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groups"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[GroupsResponseListAllGroups],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def retrieve_a_group(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GroupsResponseRetrieveAGroup, RetrieveAGroupErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the group to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groups/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[GroupsResponseRetrieveAGroup],
            error_mapper=retrieve_a_group_error_mapper,
            request_options=request_options,
        )

    def update_a_group(
        self,
        id_: int,
        *,
        body: GroupsRequestUpdateAGroup | GroupsRequestUpdateAGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupsResponse, UpdateAGroupErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the group to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/groups/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsRequestUpdateAGroup | GroupsRequestUpdateAGroupDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[GroupsResponse],
            error_mapper=update_a_group_error_mapper,
            request_options=request_options,
        )

    def update_custom_field_field_group(
        self,
        group_id: str,
        *,
        body: (
            GroupMembersRequestUpdateCustomFieldFieldGroup | GroupMembersRequestUpdateCustomFieldFieldGroupDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupMembersResponse, UpdateCustomFieldFieldGroupErrorBody]:
        """Send a ``PUT`` request.

        Args:
            group_id: Field group ID (see notes)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/groupMembers/{groupId}"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GroupMembersRequestUpdateCustomFieldFieldGroup
                    | GroupMembersRequestUpdateCustomFieldFieldGroupDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[GroupMembersResponse],
            error_mapper=update_custom_field_field_group_error_mapper,
            request_options=request_options,
        )


class AsyncGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_custom_field_to_field_group(
        self,
        *,
        body: GroupMembersRequest | GroupMembersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupMembersResponse, AddCustomFieldToFieldGroupErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/groupMembers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupMembersRequest | GroupMembersRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[GroupMembersResponse],
            error_mapper=add_custom_field_to_field_group_error_mapper,
            request_options=request_options,
        )

    async def create_a_custom_field_group(
        self,
        *,
        group_definition_label: str | None = None,
        group_definition_ordernum: int | None = None,
        group_definition_group_type: int | None = None,
        body: GroupDefinitionsRequest | GroupDefinitionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupDefinitionsResponse, CreateACustomFieldGroupErrorBody]:
        """Create a Custom Field Group

        Args:
            group_definition_label: Field Group Name
            group_definition_ordernum: The order the custom field group will be shown
            group_definition_group_type: The group type (see note)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/groupDefinitions"),
            query_params=[
                param[str | None]("groupDefinition.label", group_definition_label),
                param[int | None]("groupDefinition.ordernum", group_definition_ordernum),
                param[int | None]("groupDefinition.groupType", group_definition_group_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupDefinitionsRequest | GroupDefinitionsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[GroupDefinitionsResponse],
            error_mapper=create_a_custom_field_group_error_mapper,
            request_options=request_options,
        )

    async def create_a_new_group(
        self,
        *,
        body: GroupsRequest | GroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupsResponse, RawError]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsRequest | GroupsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[GroupsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_a_group_1(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAGroup1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the group to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/groups/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_a_group1_error_mapper,
            request_options=request_options,
        )

    async def delete_custom_field_field_group(
        self, group_id: str, *, body: Any | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomFieldFieldGroupErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            group_id: Group ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/groupMembers/{groupID}"),
            path_params=[param[str]("groupID", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Any | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_custom_field_field_group_error_mapper,
            request_options=request_options,
        )

    async def get_all_custom_field_groups(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GroupMembersResponseGetAllCustomFieldGroups, GetAllCustomFieldGroupsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groupMembers"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[GroupMembersResponseGetAllCustomFieldGroups],
            error_mapper=get_all_custom_field_groups_error_mapper,
            request_options=request_options,
        )

    async def get_custom_field_to_field_group(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GroupMembersResponseGetCustomFieldToFieldGroup, GetCustomFieldToFieldGroupErrorBody]:
        """Send a ``GET`` request.

        Args:
            group_id: Group ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groupMembers/{groupID}"),
            path_params=[param[str]("groupID", group_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[GroupMembersResponseGetCustomFieldToFieldGroup],
            error_mapper=get_custom_field_to_field_group_error_mapper,
            request_options=request_options,
        )

    async def list_all_group_limits(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GroupLimitsResponse, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groupLimits"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[GroupLimitsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_all_groups(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GroupsResponseListAllGroups, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groups"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[GroupsResponseListAllGroups],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def retrieve_a_group(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GroupsResponseRetrieveAGroup, RetrieveAGroupErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the group to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/groups/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[GroupsResponseRetrieveAGroup],
            error_mapper=retrieve_a_group_error_mapper,
            request_options=request_options,
        )

    async def update_a_group(
        self,
        id_: int,
        *,
        body: GroupsRequestUpdateAGroup | GroupsRequestUpdateAGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupsResponse, UpdateAGroupErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the group to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/groups/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupsRequestUpdateAGroup | GroupsRequestUpdateAGroupDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[GroupsResponse],
            error_mapper=update_a_group_error_mapper,
            request_options=request_options,
        )

    async def update_custom_field_field_group(
        self,
        group_id: str,
        *,
        body: (
            GroupMembersRequestUpdateCustomFieldFieldGroup | GroupMembersRequestUpdateCustomFieldFieldGroupDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupMembersResponse, UpdateCustomFieldFieldGroupErrorBody]:
        """Send a ``PUT`` request.

        Args:
            group_id: Field group ID (see notes)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/groupMembers/{groupId}"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GroupMembersRequestUpdateCustomFieldFieldGroup
                    | GroupMembersRequestUpdateCustomFieldFieldGroupDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[GroupMembersResponse],
            error_mapper=update_custom_field_field_group_error_mapper,
            request_options=request_options,
        )

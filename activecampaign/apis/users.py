from __future__ import annotations

from typing import Any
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
from ..errors.create_user_error import CreateUserErrorBody, create_user_error_mapper
from ..errors.delete_user_error import DeleteUserErrorBody, delete_user_error_mapper
from ..errors.get_user_email_error import GetUserEmailErrorBody, get_user_email_error_mapper
from ..errors.get_user_error import GetUserErrorBody, get_user_error_mapper
from ..errors.get_user_loggedin_error import GetUserLoggedinErrorBody, get_user_loggedin_error_mapper
from ..errors.get_user_username_error import GetUserUsernameErrorBody, get_user_username_error_mapper
from ..errors.list_all_users_error import ListAllUsersErrorBody, list_all_users_error_mapper
from ..errors.update_user_error import UpdateUserErrorBody, update_user_error_mapper
from ..models.users_email_response import UsersEmailResponse
from ..models.users_me_response import UsersMeResponse
from ..models.users_request import UsersRequest, UsersRequestDict
from ..models.users_request_update_user import UsersRequestUpdateUser, UsersRequestUpdateUserDict
from ..models.users_response import UsersResponse
from ..models.users_response_get_user import UsersResponseGetUser
from ..models.users_response_list_all_users import UsersResponseListAllUsers
from ..models.users_response_update_user import UsersResponseUpdateUser
from ..models.users_username_response import UsersUsernameResponse
from ..server.server import Server


class Users:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UsersWithRawResponse(client, server, auth)

    def create_user(
        self,
        *,
        body: UsersRequest | UsersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsersResponse:
        """Create a new user

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.create_user(body=body, request_options=request_options))

    def delete_user(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete an existing user

        Args:
            id_: ID of the user you wish to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.delete_user(id_, request_options=request_options))

    def get_user(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> UsersResponseGetUser:
        """Retrieve an existing user

        Args:
            id_: ID of the user you want to view
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_user(id_, request_options=request_options))

    def get_user_email(self, email: str, *, request_options: RequestOptionsOrDict | None = None) -> UsersEmailResponse:
        """Retrieve an existing user by looking up their email address

        Args:
            email: Email address of the user you want to view
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_user_email(email, request_options=request_options))

    def get_user_loggedin(self, *, request_options: RequestOptionsOrDict | None = None) -> UsersMeResponse:
        """Retrieve the logged-in user

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_user_loggedin(request_options=request_options))

    def get_user_username(
        self, username: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> UsersUsernameResponse:
        """Retrieve an existing user by looking up their username

        Args:
            username: Username of the user you want to view
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_user_username(username, request_options=request_options))

    def list_all_users(self, *, request_options: RequestOptionsOrDict | None = None) -> UsersResponseListAllUsers:
        """List all existing users

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.list_all_users(request_options=request_options))

    def update_user(
        self,
        id_: int,
        *,
        body: UsersRequestUpdateUser | UsersRequestUpdateUserDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UsersResponseUpdateUser:
        """Update an existing user

        Args:
            id_: ID of the user
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.update_user(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UsersWithRawResponse:
        return self._with_raw_response


class AsyncUsers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUsersWithRawResponse(client, server, auth)

    async def create_user(
        self,
        *,
        body: UsersRequest | UsersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsersResponse:
        """Create a new user

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.create_user(body=body, request_options=request_options))

    async def delete_user(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing user

        Args:
            id_: ID of the user you wish to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.delete_user(id_, request_options=request_options))

    async def get_user(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsersResponseGetUser:
        """Retrieve an existing user

        Args:
            id_: ID of the user you want to view
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_user(id_, request_options=request_options))

    async def get_user_email(
        self, email: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsersEmailResponse:
        """Retrieve an existing user by looking up their email address

        Args:
            email: Email address of the user you want to view
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_user_email(email, request_options=request_options))

    async def get_user_loggedin(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> UsersMeResponse:
        """Retrieve the logged-in user

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_user_loggedin(request_options=request_options))

    async def get_user_username(
        self, username: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsersUsernameResponse:
        """Retrieve an existing user by looking up their username

        Args:
            username: Username of the user you want to view
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_user_username(username, request_options=request_options))

    async def list_all_users(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UsersResponseListAllUsers:
        """List all existing users

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.list_all_users(request_options=request_options))

    async def update_user(
        self,
        id_: int,
        *,
        body: UsersRequestUpdateUser | UsersRequestUpdateUserDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UsersResponseUpdateUser:
        """Update an existing user

        Args:
            id_: ID of the user
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.update_user(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUsersWithRawResponse:
        return self._with_raw_response


class UsersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_user(
        self,
        *,
        body: UsersRequest | UsersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsersResponse, CreateUserErrorBody]:
        """Create a new user

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/users"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersRequest | UsersRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[UsersResponse],
            error_mapper=create_user_error_mapper,
            request_options=request_options,
        )

    def delete_user(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteUserErrorBody]:
        """Delete an existing user

        Args:
            id_: ID of the user you wish to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/users/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    def get_user(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsersResponseGetUser, GetUserErrorBody]:
        """Retrieve an existing user

        Args:
            id_: ID of the user you want to view
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[UsersResponseGetUser],
            error_mapper=get_user_error_mapper,
            request_options=request_options,
        )

    def get_user_email(
        self, email: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsersEmailResponse, GetUserEmailErrorBody]:
        """Retrieve an existing user by looking up their email address

        Args:
            email: Email address of the user you want to view
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users/email/{email}"),
            path_params=[param[str]("email", email)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[UsersEmailResponse],
            error_mapper=get_user_email_error_mapper,
            request_options=request_options,
        )

    def get_user_loggedin(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsersMeResponse, GetUserLoggedinErrorBody]:
        """Retrieve the logged-in user

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users/me"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[UsersMeResponse],
            error_mapper=get_user_loggedin_error_mapper,
            request_options=request_options,
        )

    def get_user_username(
        self, username: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsersUsernameResponse, GetUserUsernameErrorBody]:
        """Retrieve an existing user by looking up their username

        Args:
            username: Username of the user you want to view
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users/username/{username}"),
            path_params=[param[str]("username", username)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[UsersUsernameResponse],
            error_mapper=get_user_username_error_mapper,
            request_options=request_options,
        )

    def list_all_users(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UsersResponseListAllUsers, ListAllUsersErrorBody]:
        """List all existing users

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[UsersResponseListAllUsers],
            error_mapper=list_all_users_error_mapper,
            request_options=request_options,
        )

    def update_user(
        self,
        id_: int,
        *,
        body: UsersRequestUpdateUser | UsersRequestUpdateUserDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UsersResponseUpdateUser, UpdateUserErrorBody]:
        """Update an existing user

        Args:
            id_: ID of the user
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/users/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersRequestUpdateUser | UsersRequestUpdateUserDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[UsersResponseUpdateUser],
            error_mapper=update_user_error_mapper,
            request_options=request_options,
        )


class AsyncUsersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_user(
        self,
        *,
        body: UsersRequest | UsersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsersResponse, CreateUserErrorBody]:
        """Create a new user

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/users"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersRequest | UsersRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[UsersResponse],
            error_mapper=create_user_error_mapper,
            request_options=request_options,
        )

    async def delete_user(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteUserErrorBody]:
        """Delete an existing user

        Args:
            id_: ID of the user you wish to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/users/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    async def get_user(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsersResponseGetUser, GetUserErrorBody]:
        """Retrieve an existing user

        Args:
            id_: ID of the user you want to view
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[UsersResponseGetUser],
            error_mapper=get_user_error_mapper,
            request_options=request_options,
        )

    async def get_user_email(
        self, email: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsersEmailResponse, GetUserEmailErrorBody]:
        """Retrieve an existing user by looking up their email address

        Args:
            email: Email address of the user you want to view
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users/email/{email}"),
            path_params=[param[str]("email", email)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[UsersEmailResponse],
            error_mapper=get_user_email_error_mapper,
            request_options=request_options,
        )

    async def get_user_loggedin(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsersMeResponse, GetUserLoggedinErrorBody]:
        """Retrieve the logged-in user

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users/me"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[UsersMeResponse],
            error_mapper=get_user_loggedin_error_mapper,
            request_options=request_options,
        )

    async def get_user_username(
        self, username: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsersUsernameResponse, GetUserUsernameErrorBody]:
        """Retrieve an existing user by looking up their username

        Args:
            username: Username of the user you want to view
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users/username/{username}"),
            path_params=[param[str]("username", username)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[UsersUsernameResponse],
            error_mapper=get_user_username_error_mapper,
            request_options=request_options,
        )

    async def list_all_users(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UsersResponseListAllUsers, ListAllUsersErrorBody]:
        """List all existing users

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[UsersResponseListAllUsers],
            error_mapper=list_all_users_error_mapper,
            request_options=request_options,
        )

    async def update_user(
        self,
        id_: int,
        *,
        body: UsersRequestUpdateUser | UsersRequestUpdateUserDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UsersResponseUpdateUser, UpdateUserErrorBody]:
        """Update an existing user

        Args:
            id_: ID of the user
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/users/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersRequestUpdateUser | UsersRequestUpdateUserDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[UsersResponseUpdateUser],
            error_mapper=update_user_error_mapper,
            request_options=request_options,
        )

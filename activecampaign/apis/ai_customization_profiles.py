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
from ..errors.delete_ai_customizations_profiles_delete_error import (
    DeleteAiCustomizationsProfilesDeleteErrorBody,
    delete_ai_customizations_profiles_delete_error_mapper,
)
from ..errors.get_ai_customizations_profiles_get_by_child_account_error import (
    GetAiCustomizationsProfilesGetByChildAccountErrorBody,
    get_ai_customizations_profiles_get_by_child_account_error_mapper,
)
from ..errors.get_ai_customizations_profiles_get_error import (
    GetAiCustomizationsProfilesGetErrorBody,
    get_ai_customizations_profiles_get_error_mapper,
)
from ..errors.get_ai_customizations_profiles_list_error import (
    GetAiCustomizationsProfilesListErrorBody,
    get_ai_customizations_profiles_list_error_mapper,
)
from ..errors.patch_ai_customizations_profiles_assign_accounts_error import (
    PatchAiCustomizationsProfilesAssignAccountsErrorBody,
    patch_ai_customizations_profiles_assign_accounts_error_mapper,
)
from ..errors.patch_ai_customizations_profiles_update_error import (
    PatchAiCustomizationsProfilesUpdateErrorBody,
    patch_ai_customizations_profiles_update_error_mapper,
)
from ..errors.post_ai_customizations_profiles_create_error import (
    PostAiCustomizationsProfilesCreateErrorBody,
    post_ai_customizations_profiles_create_error_mapper,
)
from ..models.api_ai_customizations_v1_profiles_child_accounts_response import (
    ApiAiCustomizationsV1ProfilesChildAccountsResponse,
)
from ..models.create_profile_request import CreateProfileRequest, CreateProfileRequestDict
from ..models.create_profile_response import CreateProfileResponse
from ..models.profile_list_response import ProfileListResponse
from ..models.profile_response import ProfileResponse
from ..models.unions.assign_accounts_to_profile_request_patch_ai_customizations_profiles_assign_accounts_one_of import (
    AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOf,
    AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOfDict,
)
from ..models.update_profile_request import UpdateProfileRequest, UpdateProfileRequestDict
from ..server.server import Server


class AiCustomizationProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AiCustomizationProfilesWithRawResponse(client, server, auth)

    def delete_ai_customizations_profiles_delete(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``DELETE`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Profile was successfully deleted (204 No Content).

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.delete_ai_customizations_profiles_delete(id_, request_options=request_options)
        )

    def get_ai_customizations_profiles_get(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ProfileResponse:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Profile details

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(self._with_raw_response.get_ai_customizations_profiles_get(id_, request_options=request_options))

    def get_ai_customizations_profiles_get_by_child_account(
        self, child_account_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiAiCustomizationsV1ProfilesChildAccountsResponse:
        """Send a ``GET`` request.

        Args:
            child_account_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            AI customization profile assigned to the child account, or null when none is assigned (or the account does
            not belong to the reseller).

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_ai_customizations_profiles_get_by_child_account(
                child_account_id, request_options=request_options
            ),
        )

    def get_ai_customizations_profiles_list(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ProfileListResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Profile details

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(self._with_raw_response.get_ai_customizations_profiles_list(request_options=request_options))

    def patch_ai_customizations_profiles_assign_accounts(
        self,
        id_: int,
        body: (
            AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOf
            | AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOfDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accounts successfully assigned to profile

        Raises:
            ApiError: Bad Request Authorization error One or more accounts are invalid or do not belong to this reseller
                Not Found Unprocessable Content ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.patch_ai_customizations_profiles_assign_accounts(
                id_, body, request_options=request_options
            ),
        )

    def patch_ai_customizations_profiles_update(
        self,
        id_: int,
        body: UpdateProfileRequest | UpdateProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ProfileResponse:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Profile updated successfully

        Raises:
            ApiError: Bad Request Authorization error Not Found Request failed due to a conflict with the current state
                of AI customization profiles Unprocessable Content ``error`` is ``ApiErrorResponse | Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.patch_ai_customizations_profiles_update(id_, body, request_options=request_options)
        )

    def post_ai_customizations_profiles_create(
        self,
        body: CreateProfileRequest | CreateProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProfileResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Profile details

        Raises:
            ApiError: Bad Request Authorization error Not Found Request failed due to a conflict with the current state
                of AI customization profiles Unprocessable Content ``error`` is ``ApiErrorResponse | Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_ai_customizations_profiles_create(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AiCustomizationProfilesWithRawResponse:
        return self._with_raw_response


class AsyncAiCustomizationProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAiCustomizationProfilesWithRawResponse(client, server, auth)

    async def delete_ai_customizations_profiles_delete(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``DELETE`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Profile was successfully deleted (204 No Content).

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ai_customizations_profiles_delete(id_, request_options=request_options)
        )

    async def get_ai_customizations_profiles_get(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ProfileResponse:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Profile details

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ai_customizations_profiles_get(id_, request_options=request_options)
        )

    async def get_ai_customizations_profiles_get_by_child_account(
        self, child_account_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiAiCustomizationsV1ProfilesChildAccountsResponse:
        """Send a ``GET`` request.

        Args:
            child_account_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            AI customization profile assigned to the child account, or null when none is assigned (or the account does
            not belong to the reseller).

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ai_customizations_profiles_get_by_child_account(
                child_account_id, request_options=request_options
            ),
        )

    async def get_ai_customizations_profiles_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ProfileListResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Profile details

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ai_customizations_profiles_list(request_options=request_options)
        )

    async def patch_ai_customizations_profiles_assign_accounts(
        self,
        id_: int,
        body: (
            AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOf
            | AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOfDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accounts successfully assigned to profile

        Raises:
            ApiError: Bad Request Authorization error One or more accounts are invalid or do not belong to this reseller
                Not Found Unprocessable Content ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.patch_ai_customizations_profiles_assign_accounts(
                id_, body, request_options=request_options
            ),
        )

    async def patch_ai_customizations_profiles_update(
        self,
        id_: int,
        body: UpdateProfileRequest | UpdateProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ProfileResponse:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Profile updated successfully

        Raises:
            ApiError: Bad Request Authorization error Not Found Request failed due to a conflict with the current state
                of AI customization profiles Unprocessable Content ``error`` is ``ApiErrorResponse | Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_ai_customizations_profiles_update(
                id_, body, request_options=request_options
            ),
        )

    async def post_ai_customizations_profiles_create(
        self,
        body: CreateProfileRequest | CreateProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProfileResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Profile details

        Raises:
            ApiError: Bad Request Authorization error Not Found Request failed due to a conflict with the current state
                of AI customization profiles Unprocessable Content ``error`` is ``ApiErrorResponse | Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_ai_customizations_profiles_create(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAiCustomizationProfilesWithRawResponse:
        return self._with_raw_response


class AiCustomizationProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_ai_customizations_profiles_delete(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAiCustomizationsProfilesDeleteErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{id}"
            ),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=empty_response,
            error_mapper=delete_ai_customizations_profiles_delete_error_mapper,
            request_options=request_options,
        )

    def get_ai_customizations_profiles_get(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileResponse, GetAiCustomizationsProfilesGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{id}"
            ),
            path_params=[param[int]("id", id_)],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[ProfileResponse],
            error_mapper=get_ai_customizations_profiles_get_error_mapper,
            request_options=request_options,
        )

    def get_ai_customizations_profiles_get_by_child_account(
        self, child_account_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ApiAiCustomizationsV1ProfilesChildAccountsResponse, GetAiCustomizationsProfilesGetByChildAccountErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            child_account_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/child-accounts/{childAccountId}"
            ),
            path_params=[param[int]("childAccountId", child_account_id)],
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=json_decoder[ApiAiCustomizationsV1ProfilesChildAccountsResponse],
            error_mapper=get_ai_customizations_profiles_get_by_child_account_error_mapper,
            request_options=request_options,
        )

    def get_ai_customizations_profiles_list(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileListResponse, GetAiCustomizationsProfilesListErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles"
            ),
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[ProfileListResponse],
            error_mapper=get_ai_customizations_profiles_list_error_mapper,
            request_options=request_options,
        )

    def patch_ai_customizations_profiles_assign_accounts(
        self,
        id_: int,
        body: (
            AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOf
            | AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOfDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PatchAiCustomizationsProfilesAssignAccountsErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{id}/accounts"
            ),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOf
                    | AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOfDict
                )
            ](body),
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=empty_response,
            error_mapper=patch_ai_customizations_profiles_assign_accounts_error_mapper,
            request_options=request_options,
        )

    def patch_ai_customizations_profiles_update(
        self,
        id_: int,
        body: UpdateProfileRequest | UpdateProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileResponse, PatchAiCustomizationsProfilesUpdateErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{id}"
            ),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateProfileRequest | UpdateProfileRequestDict](body),
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[ProfileResponse],
            error_mapper=patch_ai_customizations_profiles_update_error_mapper,
            request_options=request_options,
        )

    def post_ai_customizations_profiles_create(
        self,
        body: CreateProfileRequest | CreateProfileRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProfileResponse, PostAiCustomizationsProfilesCreateErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateProfileRequest | CreateProfileRequestDict](body),
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[CreateProfileResponse],
            error_mapper=post_ai_customizations_profiles_create_error_mapper,
            request_options=request_options,
        )


class AsyncAiCustomizationProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_ai_customizations_profiles_delete(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAiCustomizationsProfilesDeleteErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{id}"
            ),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_empty_response,
            error_mapper=delete_ai_customizations_profiles_delete_error_mapper,
            request_options=request_options,
        )

    async def get_ai_customizations_profiles_get(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileResponse, GetAiCustomizationsProfilesGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{id}"
            ),
            path_params=[param[int]("id", id_)],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[ProfileResponse],
            error_mapper=get_ai_customizations_profiles_get_error_mapper,
            request_options=request_options,
        )

    async def get_ai_customizations_profiles_get_by_child_account(
        self, child_account_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ApiAiCustomizationsV1ProfilesChildAccountsResponse, GetAiCustomizationsProfilesGetByChildAccountErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            child_account_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/child-accounts/{childAccountId}"
            ),
            path_params=[param[int]("childAccountId", child_account_id)],
            auth_scheme=self._auth.partner_jwt_bearer_auth,
            decoder=async_json_decoder[ApiAiCustomizationsV1ProfilesChildAccountsResponse],
            error_mapper=get_ai_customizations_profiles_get_by_child_account_error_mapper,
            request_options=request_options,
        )

    async def get_ai_customizations_profiles_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileListResponse, GetAiCustomizationsProfilesListErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles"
            ),
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[ProfileListResponse],
            error_mapper=get_ai_customizations_profiles_list_error_mapper,
            request_options=request_options,
        )

    async def patch_ai_customizations_profiles_assign_accounts(
        self,
        id_: int,
        body: (
            AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOf
            | AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOfDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PatchAiCustomizationsProfilesAssignAccountsErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{id}/accounts"
            ),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOf
                    | AssignAccountsToProfileRequestPatchAiCustomizationsProfilesAssignAccountsOneOfDict
                )
            ](body),
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_empty_response,
            error_mapper=patch_ai_customizations_profiles_assign_accounts_error_mapper,
            request_options=request_options,
        )

    async def patch_ai_customizations_profiles_update(
        self,
        id_: int,
        body: UpdateProfileRequest | UpdateProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileResponse, PatchAiCustomizationsProfilesUpdateErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{id}"
            ),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateProfileRequest | UpdateProfileRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[ProfileResponse],
            error_mapper=patch_ai_customizations_profiles_update_error_mapper,
            request_options=request_options,
        )

    async def post_ai_customizations_profiles_create(
        self,
        body: CreateProfileRequest | CreateProfileRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProfileResponse, PostAiCustomizationsProfilesCreateErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateProfileRequest | CreateProfileRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[CreateProfileResponse],
            error_mapper=post_ai_customizations_profiles_create_error_mapper,
            request_options=request_options,
        )

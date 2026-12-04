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
from ..errors.delete_ai_customizations_instructions_delete_error import (
    DeleteAiCustomizationsInstructionsDeleteErrorBody,
    delete_ai_customizations_instructions_delete_error_mapper,
)
from ..errors.get_ai_customizations_instructions_get_error import (
    GetAiCustomizationsInstructionsGetErrorBody,
    get_ai_customizations_instructions_get_error_mapper,
)
from ..errors.get_ai_customizations_instructions_list_error import (
    GetAiCustomizationsInstructionsListErrorBody,
    get_ai_customizations_instructions_list_error_mapper,
)
from ..errors.patch_ai_customizations_instructions_update_error import (
    PatchAiCustomizationsInstructionsUpdateErrorBody,
    patch_ai_customizations_instructions_update_error_mapper,
)
from ..errors.post_ai_customizations_instructions_create_error import (
    PostAiCustomizationsInstructionsCreateErrorBody,
    post_ai_customizations_instructions_create_error_mapper,
)
from ..models.create_custom_instruction_request import (
    CreateCustomInstructionRequest,
    CreateCustomInstructionRequestDict,
)
from ..models.create_custom_instruction_response import CreateCustomInstructionResponse
from ..models.custom_instruction_list_response import CustomInstructionListResponse
from ..models.custom_instruction_response import CustomInstructionResponse
from ..models.unions.update_custom_instruction_request_patch_ai_customizations_instructions_update_one_of import (
    UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOf,
    UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOfDict,
)
from ..server.server import Server


class AiCustomizationInstructions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AiCustomizationInstructionsWithRawResponse(client, server, auth)

    def delete_ai_customizations_instructions_delete(
        self, profile_id: int, instruction_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``DELETE`` request.

        Args:
            profile_id: Value sent with the request.
            instruction_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Custom Instruction was successfully deleted (204 No Content).

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.delete_ai_customizations_instructions_delete(
                profile_id, instruction_id, request_options=request_options
            ),
        )

    def get_ai_customizations_instructions_get(
        self, profile_id: int, instruction_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> CustomInstructionResponse:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            instruction_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Custom instruction details

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_ai_customizations_instructions_get(
                profile_id, instruction_id, request_options=request_options
            ),
        )

    def get_ai_customizations_instructions_list(
        self, profile_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> CustomInstructionListResponse:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of custom instructions for the profile

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_ai_customizations_instructions_list(profile_id, request_options=request_options)
        )

    def patch_ai_customizations_instructions_update(
        self,
        profile_id: int,
        instruction_id: int,
        body: (
            UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOf
            | UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOfDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomInstructionResponse:
        """Send a ``PATCH`` request.

        Args:
            profile_id: Value sent with the request.
            instruction_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Profile details

        Raises:
            ApiError: Bad Request Authorization error Not Found Unprocessable Content ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            self._with_raw_response.patch_ai_customizations_instructions_update(
                profile_id, instruction_id, body, request_options=request_options
            ),
        )

    def post_ai_customizations_instructions_create(
        self,
        profile_id: int,
        body: CreateCustomInstructionRequest | CreateCustomInstructionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCustomInstructionResponse:
        """Send a ``POST`` request.

        Args:
            profile_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Custom instruction created successfully

        Raises:
            ApiError: Bad Request Authorization error Not Found Unprocessable Content ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            self._with_raw_response.post_ai_customizations_instructions_create(
                profile_id, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AiCustomizationInstructionsWithRawResponse:
        return self._with_raw_response


class AsyncAiCustomizationInstructions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAiCustomizationInstructionsWithRawResponse(client, server, auth)

    async def delete_ai_customizations_instructions_delete(
        self, profile_id: int, instruction_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``DELETE`` request.

        Args:
            profile_id: Value sent with the request.
            instruction_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Custom Instruction was successfully deleted (204 No Content).

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ai_customizations_instructions_delete(
                profile_id, instruction_id, request_options=request_options
            ),
        )

    async def get_ai_customizations_instructions_get(
        self, profile_id: int, instruction_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CustomInstructionResponse:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            instruction_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Custom instruction details

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ai_customizations_instructions_get(
                profile_id, instruction_id, request_options=request_options
            ),
        )

    async def get_ai_customizations_instructions_list(
        self, profile_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CustomInstructionListResponse:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of custom instructions for the profile

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ai_customizations_instructions_list(
                profile_id, request_options=request_options
            ),
        )

    async def patch_ai_customizations_instructions_update(
        self,
        profile_id: int,
        instruction_id: int,
        body: (
            UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOf
            | UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOfDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomInstructionResponse:
        """Send a ``PATCH`` request.

        Args:
            profile_id: Value sent with the request.
            instruction_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Profile details

        Raises:
            ApiError: Bad Request Authorization error Not Found Unprocessable Content ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            await self._with_raw_response.patch_ai_customizations_instructions_update(
                profile_id, instruction_id, body, request_options=request_options
            ),
        )

    async def post_ai_customizations_instructions_create(
        self,
        profile_id: int,
        body: CreateCustomInstructionRequest | CreateCustomInstructionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCustomInstructionResponse:
        """Send a ``POST`` request.

        Args:
            profile_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Custom instruction created successfully

        Raises:
            ApiError: Bad Request Authorization error Not Found Unprocessable Content ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            await self._with_raw_response.post_ai_customizations_instructions_create(
                profile_id, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAiCustomizationInstructionsWithRawResponse:
        return self._with_raw_response


class AiCustomizationInstructionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_ai_customizations_instructions_delete(
        self, profile_id: int, instruction_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAiCustomizationsInstructionsDeleteErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            profile_id: Value sent with the request.
            instruction_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/instructions/{instruction_id}"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("instruction_id", instruction_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=empty_response,
            error_mapper=delete_ai_customizations_instructions_delete_error_mapper,
            request_options=request_options,
        )

    def get_ai_customizations_instructions_get(
        self, profile_id: int, instruction_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CustomInstructionResponse, GetAiCustomizationsInstructionsGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            instruction_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/instructions/{instruction_id}"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("instruction_id", instruction_id)],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[CustomInstructionResponse],
            error_mapper=get_ai_customizations_instructions_get_error_mapper,
            request_options=request_options,
        )

    def get_ai_customizations_instructions_list(
        self, profile_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CustomInstructionListResponse, GetAiCustomizationsInstructionsListErrorBody]:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/instructions"
            ),
            path_params=[param[int]("profile_id", profile_id)],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[CustomInstructionListResponse],
            error_mapper=get_ai_customizations_instructions_list_error_mapper,
            request_options=request_options,
        )

    def patch_ai_customizations_instructions_update(
        self,
        profile_id: int,
        instruction_id: int,
        body: (
            UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOf
            | UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOfDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomInstructionResponse, PatchAiCustomizationsInstructionsUpdateErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            profile_id: Value sent with the request.
            instruction_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/instructions/{instruction_id}"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("instruction_id", instruction_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOf
                    | UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOfDict
                )
            ](body),
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[CustomInstructionResponse],
            error_mapper=patch_ai_customizations_instructions_update_error_mapper,
            request_options=request_options,
        )

    def post_ai_customizations_instructions_create(
        self,
        profile_id: int,
        body: CreateCustomInstructionRequest | CreateCustomInstructionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomInstructionResponse, PostAiCustomizationsInstructionsCreateErrorBody]:
        """Send a ``POST`` request.

        Args:
            profile_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/instructions"
            ),
            path_params=[param[int]("profile_id", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateCustomInstructionRequest | CreateCustomInstructionRequestDict](body),
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[CreateCustomInstructionResponse],
            error_mapper=post_ai_customizations_instructions_create_error_mapper,
            request_options=request_options,
        )


class AsyncAiCustomizationInstructionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_ai_customizations_instructions_delete(
        self, profile_id: int, instruction_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAiCustomizationsInstructionsDeleteErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            profile_id: Value sent with the request.
            instruction_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/instructions/{instruction_id}"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("instruction_id", instruction_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_empty_response,
            error_mapper=delete_ai_customizations_instructions_delete_error_mapper,
            request_options=request_options,
        )

    async def get_ai_customizations_instructions_get(
        self, profile_id: int, instruction_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CustomInstructionResponse, GetAiCustomizationsInstructionsGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            instruction_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/instructions/{instruction_id}"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("instruction_id", instruction_id)],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[CustomInstructionResponse],
            error_mapper=get_ai_customizations_instructions_get_error_mapper,
            request_options=request_options,
        )

    async def get_ai_customizations_instructions_list(
        self, profile_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CustomInstructionListResponse, GetAiCustomizationsInstructionsListErrorBody]:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/instructions"
            ),
            path_params=[param[int]("profile_id", profile_id)],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[CustomInstructionListResponse],
            error_mapper=get_ai_customizations_instructions_list_error_mapper,
            request_options=request_options,
        )

    async def patch_ai_customizations_instructions_update(
        self,
        profile_id: int,
        instruction_id: int,
        body: (
            UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOf
            | UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOfDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomInstructionResponse, PatchAiCustomizationsInstructionsUpdateErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            profile_id: Value sent with the request.
            instruction_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/instructions/{instruction_id}"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("instruction_id", instruction_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOf
                    | UpdateCustomInstructionRequestPatchAiCustomizationsInstructionsUpdateOneOfDict
                )
            ](body),
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[CustomInstructionResponse],
            error_mapper=patch_ai_customizations_instructions_update_error_mapper,
            request_options=request_options,
        )

    async def post_ai_customizations_instructions_create(
        self,
        profile_id: int,
        body: CreateCustomInstructionRequest | CreateCustomInstructionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomInstructionResponse, PostAiCustomizationsInstructionsCreateErrorBody]:
        """Send a ``POST`` request.

        Args:
            profile_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/instructions"
            ),
            path_params=[param[int]("profile_id", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateCustomInstructionRequest | CreateCustomInstructionRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[CreateCustomInstructionResponse],
            error_mapper=post_ai_customizations_instructions_create_error_mapper,
            request_options=request_options,
        )

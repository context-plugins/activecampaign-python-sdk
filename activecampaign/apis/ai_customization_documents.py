from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
    AsyncFileInput,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    FileInput,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    file_part,
    json_body,
    json_decoder,
    multipart_body,
    param,
    unwrap,
)
from ..errors.delete_ai_customizations_documents_delete_error import (
    DeleteAiCustomizationsDocumentsDeleteErrorBody,
    delete_ai_customizations_documents_delete_error_mapper,
)
from ..errors.get_ai_customizations_documents_download_error import (
    GetAiCustomizationsDocumentsDownloadErrorBody,
    get_ai_customizations_documents_download_error_mapper,
)
from ..errors.get_ai_customizations_documents_get_error import (
    GetAiCustomizationsDocumentsGetErrorBody,
    get_ai_customizations_documents_get_error_mapper,
)
from ..errors.get_ai_customizations_documents_list_error import (
    GetAiCustomizationsDocumentsListErrorBody,
    get_ai_customizations_documents_list_error_mapper,
)
from ..errors.patch_ai_customizations_documents_update_error import (
    PatchAiCustomizationsDocumentsUpdateErrorBody,
    patch_ai_customizations_documents_update_error_mapper,
)
from ..errors.post_ai_customizations_documents_upload_error import (
    PostAiCustomizationsDocumentsUploadErrorBody,
    post_ai_customizations_documents_upload_error_mapper,
)
from ..models.document_download_url_response import DocumentDownloadUrlResponse
from ..models.enums.tag_model import TagModelOrStr
from ..models.profile_document_list_response import ProfileDocumentListResponse
from ..models.profile_document_response import ProfileDocumentResponse
from ..models.update_document_request import UpdateDocumentRequest, UpdateDocumentRequestDict
from ..server.server import Server


class AiCustomizationDocuments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AiCustomizationDocumentsWithRawResponse(client, server, auth)

    def delete_ai_customizations_documents_delete(
        self, profile_id: int, document_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``DELETE`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Document was successfully deleted (204 No Content).

        Raises:
            ApiError: Bad Request Authorization error Profile or document not found ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            self._with_raw_response.delete_ai_customizations_documents_delete(
                profile_id, document_id, request_options=request_options
            ),
        )

    def get_ai_customizations_documents_download(
        self, profile_id: int, document_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> DocumentDownloadUrlResponse:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Presigned S3 URL for downloading the document file

        Raises:
            ApiError: Bad Request Authorization error Profile, document, or revision not found ``error`` is
                ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_ai_customizations_documents_download(
                profile_id, document_id, request_options=request_options
            ),
        )

    def get_ai_customizations_documents_get(
        self, profile_id: int, document_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ProfileDocumentResponse:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Document details

        Raises:
            ApiError: Bad Request Authorization error Profile or document not found ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_ai_customizations_documents_get(
                profile_id, document_id, request_options=request_options
            ),
        )

    def get_ai_customizations_documents_list(
        self,
        profile_id: int,
        *,
        page: int | None = 1,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ProfileDocumentListResponse:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated list of documents for the profile

        Raises:
            ApiError: Bad Request Authorization error Profile not found ``error`` is ``ApiErrorResponse | Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_ai_customizations_documents_list(
                profile_id, page=page, limit=limit, request_options=request_options
            ),
        )

    def patch_ai_customizations_documents_update(
        self,
        profile_id: int,
        document_id: int,
        body: UpdateDocumentRequest | UpdateDocumentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ProfileDocumentResponse:
        """Send a ``PATCH`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated document details

        Raises:
            ApiError: Bad Request Authorization error Profile or document not found Validation failed ``error`` is
                ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.patch_ai_customizations_documents_update(
                profile_id, document_id, body, request_options=request_options
            ),
        )

    def post_ai_customizations_documents_upload(
        self,
        profile_id: str,
        file: FileInput,
        *,
        description: str | None = None,
        tags: list[TagModelOrStr] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ProfileDocumentResponse:
        """Send a ``POST`` request.

        Args:
            profile_id: Value sent with the request.
            file: Value sent with the request.
            description: Value sent with the request.
            tags: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Document uploaded and revision created with extraction pending

        Raises:
            ApiError: Bad Request Authorization error Profile not found Validation failed ``error`` is
                ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.post_ai_customizations_documents_upload(
                profile_id, file, description=description, tags=tags, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AiCustomizationDocumentsWithRawResponse:
        return self._with_raw_response


class AsyncAiCustomizationDocuments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAiCustomizationDocumentsWithRawResponse(client, server, auth)

    async def delete_ai_customizations_documents_delete(
        self, profile_id: int, document_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``DELETE`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Document was successfully deleted (204 No Content).

        Raises:
            ApiError: Bad Request Authorization error Profile or document not found ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ai_customizations_documents_delete(
                profile_id, document_id, request_options=request_options
            ),
        )

    async def get_ai_customizations_documents_download(
        self, profile_id: int, document_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DocumentDownloadUrlResponse:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Presigned S3 URL for downloading the document file

        Raises:
            ApiError: Bad Request Authorization error Profile, document, or revision not found ``error`` is
                ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ai_customizations_documents_download(
                profile_id, document_id, request_options=request_options
            ),
        )

    async def get_ai_customizations_documents_get(
        self, profile_id: int, document_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ProfileDocumentResponse:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Document details

        Raises:
            ApiError: Bad Request Authorization error Profile or document not found ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ai_customizations_documents_get(
                profile_id, document_id, request_options=request_options
            ),
        )

    async def get_ai_customizations_documents_list(
        self,
        profile_id: int,
        *,
        page: int | None = 1,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ProfileDocumentListResponse:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Paginated list of documents for the profile

        Raises:
            ApiError: Bad Request Authorization error Profile not found ``error`` is ``ApiErrorResponse | Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_ai_customizations_documents_list(
                profile_id, page=page, limit=limit, request_options=request_options
            ),
        )

    async def patch_ai_customizations_documents_update(
        self,
        profile_id: int,
        document_id: int,
        body: UpdateDocumentRequest | UpdateDocumentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ProfileDocumentResponse:
        """Send a ``PATCH`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Updated document details

        Raises:
            ApiError: Bad Request Authorization error Profile or document not found Validation failed ``error`` is
                ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.patch_ai_customizations_documents_update(
                profile_id, document_id, body, request_options=request_options
            ),
        )

    async def post_ai_customizations_documents_upload(
        self,
        profile_id: str,
        file: AsyncFileInput,
        *,
        description: str | None = None,
        tags: list[TagModelOrStr] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ProfileDocumentResponse:
        """Send a ``POST`` request.

        Args:
            profile_id: Value sent with the request.
            file: Value sent with the request.
            description: Value sent with the request.
            tags: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Document uploaded and revision created with extraction pending

        Raises:
            ApiError: Bad Request Authorization error Profile not found Validation failed ``error`` is
                ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.post_ai_customizations_documents_upload(
                profile_id, file, description=description, tags=tags, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAiCustomizationDocumentsWithRawResponse:
        return self._with_raw_response


class AiCustomizationDocumentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_ai_customizations_documents_delete(
        self, profile_id: int, document_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAiCustomizationsDocumentsDeleteErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/documents/{document_id}"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("document_id", document_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=empty_response,
            error_mapper=delete_ai_customizations_documents_delete_error_mapper,
            request_options=request_options,
        )

    def get_ai_customizations_documents_download(
        self, profile_id: int, document_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DocumentDownloadUrlResponse, GetAiCustomizationsDocumentsDownloadErrorBody]:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/documents/{document_id}/download"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("document_id", document_id)],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[DocumentDownloadUrlResponse],
            error_mapper=get_ai_customizations_documents_download_error_mapper,
            request_options=request_options,
        )

    def get_ai_customizations_documents_get(
        self, profile_id: int, document_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileDocumentResponse, GetAiCustomizationsDocumentsGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/documents/{document_id}"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("document_id", document_id)],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[ProfileDocumentResponse],
            error_mapper=get_ai_customizations_documents_get_error_mapper,
            request_options=request_options,
        )

    def get_ai_customizations_documents_list(
        self,
        profile_id: int,
        *,
        page: int | None = 1,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileDocumentListResponse, GetAiCustomizationsDocumentsListErrorBody]:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/documents"
            ),
            path_params=[param[int]("profile_id", profile_id)],
            query_params=[param[int | None]("page", page), param[int | None]("limit", limit)],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[ProfileDocumentListResponse],
            error_mapper=get_ai_customizations_documents_list_error_mapper,
            request_options=request_options,
        )

    def patch_ai_customizations_documents_update(
        self,
        profile_id: int,
        document_id: int,
        body: UpdateDocumentRequest | UpdateDocumentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileDocumentResponse, PatchAiCustomizationsDocumentsUpdateErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/documents/{document_id}"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("document_id", document_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateDocumentRequest | UpdateDocumentRequestDict](body),
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[ProfileDocumentResponse],
            error_mapper=patch_ai_customizations_documents_update_error_mapper,
            request_options=request_options,
        )

    def post_ai_customizations_documents_upload(
        self,
        profile_id: str,
        file: FileInput,
        *,
        description: str | None = None,
        tags: list[TagModelOrStr] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileDocumentResponse, PostAiCustomizationsDocumentsUploadErrorBody]:
        """Send a ``POST`` request.

        Args:
            profile_id: Value sent with the request.
            file: Value sent with the request.
            description: Value sent with the request.
            tags: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/documents"
            ),
            path_params=[param[str]("profile_id", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=multipart_body(
                file_part("file", file),
                param[str | None]("description", description),
                param[list[TagModelOrStr] | None]("tags", tags),
            ),
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[ProfileDocumentResponse],
            error_mapper=post_ai_customizations_documents_upload_error_mapper,
            request_options=request_options,
        )


class AsyncAiCustomizationDocumentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_ai_customizations_documents_delete(
        self, profile_id: int, document_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAiCustomizationsDocumentsDeleteErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/documents/{document_id}"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("document_id", document_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_empty_response,
            error_mapper=delete_ai_customizations_documents_delete_error_mapper,
            request_options=request_options,
        )

    async def get_ai_customizations_documents_download(
        self, profile_id: int, document_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DocumentDownloadUrlResponse, GetAiCustomizationsDocumentsDownloadErrorBody]:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/documents/{document_id}/download"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("document_id", document_id)],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[DocumentDownloadUrlResponse],
            error_mapper=get_ai_customizations_documents_download_error_mapper,
            request_options=request_options,
        )

    async def get_ai_customizations_documents_get(
        self, profile_id: int, document_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileDocumentResponse, GetAiCustomizationsDocumentsGetErrorBody]:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/documents/{document_id}"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("document_id", document_id)],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[ProfileDocumentResponse],
            error_mapper=get_ai_customizations_documents_get_error_mapper,
            request_options=request_options,
        )

    async def get_ai_customizations_documents_list(
        self,
        profile_id: int,
        *,
        page: int | None = 1,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileDocumentListResponse, GetAiCustomizationsDocumentsListErrorBody]:
        """Send a ``GET`` request.

        Args:
            profile_id: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/documents"
            ),
            path_params=[param[int]("profile_id", profile_id)],
            query_params=[param[int | None]("page", page), param[int | None]("limit", limit)],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[ProfileDocumentListResponse],
            error_mapper=get_ai_customizations_documents_list_error_mapper,
            request_options=request_options,
        )

    async def patch_ai_customizations_documents_update(
        self,
        profile_id: int,
        document_id: int,
        body: UpdateDocumentRequest | UpdateDocumentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileDocumentResponse, PatchAiCustomizationsDocumentsUpdateErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            profile_id: Value sent with the request.
            document_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/documents/{document_id}"
            ),
            path_params=[param[int]("profile_id", profile_id), param[int]("document_id", document_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateDocumentRequest | UpdateDocumentRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[ProfileDocumentResponse],
            error_mapper=patch_ai_customizations_documents_update_error_mapper,
            request_options=request_options,
        )

    async def post_ai_customizations_documents_upload(
        self,
        profile_id: str,
        file: AsyncFileInput,
        *,
        description: str | None = None,
        tags: list[TagModelOrStr] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileDocumentResponse, PostAiCustomizationsDocumentsUploadErrorBody]:
        """Send a ``POST`` request.

        Args:
            profile_id: Value sent with the request.
            file: Value sent with the request.
            description: Value sent with the request.
            tags: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/ai-customizations/v1/profiles/{profile_id}/documents"
            ),
            path_params=[param[str]("profile_id", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=multipart_body(
                file_part("file", file),
                param[str | None]("description", description),
                param[list[TagModelOrStr] | None]("tags", tags),
            ),
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[ProfileDocumentResponse],
            error_mapper=post_ai_customizations_documents_upload_error_mapper,
            request_options=request_options,
        )

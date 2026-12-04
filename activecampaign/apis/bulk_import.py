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
from ..errors.bulk_import_contacts_error import BulkImportContactsErrorBody, bulk_import_contacts_error_mapper
from ..errors.bulk_import_status_info_error import BulkImportStatusInfoErrorBody, bulk_import_status_info_error_mapper
from ..models.import_bulk_import_request import ImportBulkImportRequest, ImportBulkImportRequestDict
from ..models.import_bulk_import_response import ImportBulkImportResponse
from ..models.import_info_response import ImportInfoResponse
from ..server.server import Server


class BulkImport:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BulkImportWithRawResponse(client, server, auth)

    def bulk_import_contacts(
        self,
        *,
        api_token: str | None = None,
        body: ImportBulkImportRequest | ImportBulkImportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ImportBulkImportResponse:
        """Send a ``POST`` request.

        Args:
            api_token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``ImportBulkImportResponseBulkImportContacts | RawError``."""
        return unwrap(
            self._with_raw_response.bulk_import_contacts(
                api_token=api_token, body=body, request_options=request_options
            ),
        )

    def bulk_import_status_info(
        self, *, batch_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ImportInfoResponse:
        """Send a ``GET`` request.

        Args:
            batch_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``ImportInfo400ErrorBulkImportStatusInfo | RawError``."""
        return unwrap(
            self._with_raw_response.bulk_import_status_info(batch_id=batch_id, request_options=request_options)
        )

    def bulk_import_status_list(self, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.bulk_import_status_list(request_options=request_options))

    @property
    def with_raw_response(self) -> BulkImportWithRawResponse:
        return self._with_raw_response


class AsyncBulkImport:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBulkImportWithRawResponse(client, server, auth)

    async def bulk_import_contacts(
        self,
        *,
        api_token: str | None = None,
        body: ImportBulkImportRequest | ImportBulkImportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ImportBulkImportResponse:
        """Send a ``POST`` request.

        Args:
            api_token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``ImportBulkImportResponseBulkImportContacts | RawError``."""
        return unwrap(
            await self._with_raw_response.bulk_import_contacts(
                api_token=api_token, body=body, request_options=request_options
            ),
        )

    async def bulk_import_status_info(
        self, *, batch_id: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ImportInfoResponse:
        """Send a ``GET`` request.

        Args:
            batch_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``ImportInfo400ErrorBulkImportStatusInfo | RawError``."""
        return unwrap(
            await self._with_raw_response.bulk_import_status_info(batch_id=batch_id, request_options=request_options)
        )

    async def bulk_import_status_list(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.bulk_import_status_list(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBulkImportWithRawResponse:
        return self._with_raw_response


class BulkImportWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def bulk_import_contacts(
        self,
        *,
        api_token: str | None = None,
        body: ImportBulkImportRequest | ImportBulkImportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportBulkImportResponse, BulkImportContactsErrorBody]:
        """Send a ``POST`` request.

        Args:
            api_token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/import/bulk_import"),
            headers=[param[str | None]("Api-Token", api_token), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportBulkImportRequest | ImportBulkImportRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ImportBulkImportResponse],
            error_mapper=bulk_import_contacts_error_mapper,
            request_options=request_options,
        )

    def bulk_import_status_info(
        self, *, batch_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ImportInfoResponse, BulkImportStatusInfoErrorBody]:
        """Send a ``GET`` request.

        Args:
            batch_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/import/info"),
            query_params=[param[str | None]("batchId", batch_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[ImportInfoResponse],
            error_mapper=bulk_import_status_info_error_mapper,
            request_options=request_options,
        )

    def bulk_import_status_list(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/import/bulk_import"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncBulkImportWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def bulk_import_contacts(
        self,
        *,
        api_token: str | None = None,
        body: ImportBulkImportRequest | ImportBulkImportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportBulkImportResponse, BulkImportContactsErrorBody]:
        """Send a ``POST`` request.

        Args:
            api_token: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/import/bulk_import"),
            headers=[param[str | None]("Api-Token", api_token), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportBulkImportRequest | ImportBulkImportRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ImportBulkImportResponse],
            error_mapper=bulk_import_contacts_error_mapper,
            request_options=request_options,
        )

    async def bulk_import_status_info(
        self, *, batch_id: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ImportInfoResponse, BulkImportStatusInfoErrorBody]:
        """Send a ``GET`` request.

        Args:
            batch_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/import/info"),
            query_params=[param[str | None]("batchId", batch_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[ImportInfoResponse],
            error_mapper=bulk_import_status_info_error_mapper,
            request_options=request_options,
        )

    async def bulk_import_status_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/import/bulk_import"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

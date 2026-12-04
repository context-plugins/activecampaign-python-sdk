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
from ..errors.delete_child_account_snapshots_delete_snapshot_error import (
    DeleteChildAccountSnapshotsDeleteSnapshotErrorBody,
    delete_child_account_snapshots_delete_snapshot_error_mapper,
)
from ..errors.get_child_account_snapshots_get_list_error import (
    GetChildAccountSnapshotsGetListErrorBody,
    get_child_account_snapshots_get_list_error_mapper,
)
from ..errors.get_child_account_snapshots_list_snapshot_by_reseller_error import (
    GetChildAccountSnapshotsListSnapshotByResellerErrorBody,
    get_child_account_snapshots_list_snapshot_by_reseller_error_mapper,
)
from ..errors.post_child_account_snapshots_create_snapshot_error import (
    PostChildAccountSnapshotsCreateSnapshotErrorBody,
    post_child_account_snapshots_create_snapshot_error_mapper,
)
from ..models.account_cloning_status_list_response import AccountCloningStatusListResponse
from ..models.am2_create_snapshot_request import Am2CreateSnapshotRequest, Am2CreateSnapshotRequestDict
from ..models.am2_get_snapshots_response import Am2GetSnapshotsResponse
from ..server.server import Server


class ChildAccountSnapshots:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ChildAccountSnapshotsWithRawResponse(client, server, auth)

    def delete_child_account_snapshots_delete_snapshot(
        self, snapshot_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``DELETE`` request.

        Args:
            snapshot_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Snapshot was successfully deleted.

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.delete_child_account_snapshots_delete_snapshot(
                snapshot_id, request_options=request_options
            ),
        )

    def get_child_account_snapshots_get_list(
        self,
        *,
        status: str | None = None,
        page: int | None = 1,
        per_page: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountCloningStatusListResponse:
        """Send a ``GET`` request.

        Args:
            status: Filter by status. Supports multiple comma-separated values (e.g., in_progress,success)
            page: Page number
            per_page: Items per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of account cloning statuses

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_child_account_snapshots_get_list(
                status=status, page=page, per_page=per_page, request_options=request_options
            ),
        )

    def get_child_account_snapshots_list_snapshot_by_reseller(
        self,
        *,
        next_cursor: str | None = "",
        limit: int | None = 25,
        name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Am2GetSnapshotsResponse:
        """Send a ``GET`` request.

        Args:
            next_cursor: Pagination cursor token for the next page of results. Use the value from the previous
                response's next_cursor.
            limit: Number of snapshots per page.
            name: Filter snapshots by name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List all snapshots of reseller accounts.

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_child_account_snapshots_list_snapshot_by_reseller(
                next_cursor=next_cursor, limit=limit, name=name, request_options=request_options
            ),
        )

    def post_child_account_snapshots_create_snapshot(
        self,
        body: Am2CreateSnapshotRequest | Am2CreateSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Snapshot was created successfully.

        Raises:
            ApiError: Bad Request Authorization error Not Found Unprocessable Content ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            self._with_raw_response.post_child_account_snapshots_create_snapshot(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ChildAccountSnapshotsWithRawResponse:
        return self._with_raw_response


class AsyncChildAccountSnapshots:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncChildAccountSnapshotsWithRawResponse(client, server, auth)

    async def delete_child_account_snapshots_delete_snapshot(
        self, snapshot_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``DELETE`` request.

        Args:
            snapshot_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Snapshot was successfully deleted.

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_child_account_snapshots_delete_snapshot(
                snapshot_id, request_options=request_options
            ),
        )

    async def get_child_account_snapshots_get_list(
        self,
        *,
        status: str | None = None,
        page: int | None = 1,
        per_page: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountCloningStatusListResponse:
        """Send a ``GET`` request.

        Args:
            status: Filter by status. Supports multiple comma-separated values (e.g., in_progress,success)
            page: Page number
            per_page: Items per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of account cloning statuses

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_child_account_snapshots_get_list(
                status=status, page=page, per_page=per_page, request_options=request_options
            ),
        )

    async def get_child_account_snapshots_list_snapshot_by_reseller(
        self,
        *,
        next_cursor: str | None = "",
        limit: int | None = 25,
        name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Am2GetSnapshotsResponse:
        """Send a ``GET`` request.

        Args:
            next_cursor: Pagination cursor token for the next page of results. Use the value from the previous
                response's next_cursor.
            limit: Number of snapshots per page.
            name: Filter snapshots by name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List all snapshots of reseller accounts.

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_child_account_snapshots_list_snapshot_by_reseller(
                next_cursor=next_cursor, limit=limit, name=name, request_options=request_options
            ),
        )

    async def post_child_account_snapshots_create_snapshot(
        self,
        body: Am2CreateSnapshotRequest | Am2CreateSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Snapshot was created successfully.

        Raises:
            ApiError: Bad Request Authorization error Not Found Unprocessable Content ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            await self._with_raw_response.post_child_account_snapshots_create_snapshot(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncChildAccountSnapshotsWithRawResponse:
        return self._with_raw_response


class ChildAccountSnapshotsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_child_account_snapshots_delete_snapshot(
        self, snapshot_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteChildAccountSnapshotsDeleteSnapshotErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            snapshot_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/child-account-snapshots/v1/{snapshotId}"
            ),
            path_params=[param[str]("snapshotId", snapshot_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=empty_response,
            error_mapper=delete_child_account_snapshots_delete_snapshot_error_mapper,
            request_options=request_options,
        )

    def get_child_account_snapshots_get_list(
        self,
        *,
        status: str | None = None,
        page: int | None = 1,
        per_page: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCloningStatusListResponse, GetChildAccountSnapshotsGetListErrorBody]:
        """Send a ``GET`` request.

        Args:
            status: Filter by status. Supports multiple comma-separated values (e.g., in_progress,success)
            page: Page number
            per_page: Items per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/child-account-snapshots/v1/status"
            ),
            query_params=[
                param[str | None]("status", status),
                param[int | None]("page", page),
                param[int | None]("per_page", per_page),
            ],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[AccountCloningStatusListResponse],
            error_mapper=get_child_account_snapshots_get_list_error_mapper,
            request_options=request_options,
        )

    def get_child_account_snapshots_list_snapshot_by_reseller(
        self,
        *,
        next_cursor: str | None = "",
        limit: int | None = 25,
        name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Am2GetSnapshotsResponse, GetChildAccountSnapshotsListSnapshotByResellerErrorBody]:
        """Send a ``GET`` request.

        Args:
            next_cursor: Pagination cursor token for the next page of results. Use the value from the previous
                response's next_cursor.
            limit: Number of snapshots per page.
            name: Filter snapshots by name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/child-account-snapshots/v1/"
            ),
            query_params=[
                param[str | None]("next_cursor", next_cursor),
                param[int | None]("limit", limit),
                param[str | None]("name", name),
            ],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[Am2GetSnapshotsResponse],
            error_mapper=get_child_account_snapshots_list_snapshot_by_reseller_error_mapper,
            request_options=request_options,
        )

    def post_child_account_snapshots_create_snapshot(
        self,
        body: Am2CreateSnapshotRequest | Am2CreateSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostChildAccountSnapshotsCreateSnapshotErrorBody]:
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
                "/api/child-account-snapshots/v1/"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Am2CreateSnapshotRequest | Am2CreateSnapshotRequestDict](body),
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=empty_response,
            error_mapper=post_child_account_snapshots_create_snapshot_error_mapper,
            request_options=request_options,
        )


class AsyncChildAccountSnapshotsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_child_account_snapshots_delete_snapshot(
        self, snapshot_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteChildAccountSnapshotsDeleteSnapshotErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            snapshot_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/child-account-snapshots/v1/{snapshotId}"
            ),
            path_params=[param[str]("snapshotId", snapshot_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_empty_response,
            error_mapper=delete_child_account_snapshots_delete_snapshot_error_mapper,
            request_options=request_options,
        )

    async def get_child_account_snapshots_get_list(
        self,
        *,
        status: str | None = None,
        page: int | None = 1,
        per_page: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCloningStatusListResponse, GetChildAccountSnapshotsGetListErrorBody]:
        """Send a ``GET`` request.

        Args:
            status: Filter by status. Supports multiple comma-separated values (e.g., in_progress,success)
            page: Page number
            per_page: Items per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/child-account-snapshots/v1/status"
            ),
            query_params=[
                param[str | None]("status", status),
                param[int | None]("page", page),
                param[int | None]("per_page", per_page),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[AccountCloningStatusListResponse],
            error_mapper=get_child_account_snapshots_get_list_error_mapper,
            request_options=request_options,
        )

    async def get_child_account_snapshots_list_snapshot_by_reseller(
        self,
        *,
        next_cursor: str | None = "",
        limit: int | None = 25,
        name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Am2GetSnapshotsResponse, GetChildAccountSnapshotsListSnapshotByResellerErrorBody]:
        """Send a ``GET`` request.

        Args:
            next_cursor: Pagination cursor token for the next page of results. Use the value from the previous
                response's next_cursor.
            limit: Number of snapshots per page.
            name: Filter snapshots by name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/child-account-snapshots/v1/"
            ),
            query_params=[
                param[str | None]("next_cursor", next_cursor),
                param[int | None]("limit", limit),
                param[str | None]("name", name),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[Am2GetSnapshotsResponse],
            error_mapper=get_child_account_snapshots_list_snapshot_by_reseller_error_mapper,
            request_options=request_options,
        )

    async def post_child_account_snapshots_create_snapshot(
        self,
        body: Am2CreateSnapshotRequest | Am2CreateSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostChildAccountSnapshotsCreateSnapshotErrorBody]:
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
                "/api/child-account-snapshots/v1/"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Am2CreateSnapshotRequest | Am2CreateSnapshotRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_empty_response,
            error_mapper=post_child_account_snapshots_create_snapshot_error_mapper,
            request_options=request_options,
        )

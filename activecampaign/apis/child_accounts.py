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
from ..errors.get_child_accounts_get_for_snapshots_error import (
    GetChildAccountsGetForSnapshotsErrorBody,
    get_child_accounts_get_for_snapshots_error_mapper,
)
from ..errors.get_child_accounts_get_list_error import (
    GetChildAccountsGetListErrorBody,
    get_child_accounts_get_list_error_mapper,
)
from ..errors.post_child_accounts_create_error import (
    PostChildAccountsCreateErrorBody,
    post_child_accounts_create_error_mapper,
)
from ..models.child_account_list_response import ChildAccountListResponse
from ..models.create_account_request import CreateAccountRequest, CreateAccountRequestDict
from ..models.enums.sort_by import SortBy, SortByOrStr
from ..models.enums.sort_direction import SortDirection, SortDirectionOrStr
from ..models.list_account_for_snapshot_response import ListAccountForSnapshotResponse
from ..server.server import Server


class ChildAccounts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ChildAccountsWithRawResponse(client, server, auth)

    def get_child_accounts_get_for_snapshots(
        self,
        *,
        sort_by: str | None = None,
        sort_direction: SortDirectionOrStr | None = None,
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAccountForSnapshotResponse:
        """Send a ``GET`` request.

        Args:
            sort_by: Field to sort by (e.g. date_time)
            sort_direction: Sort direction: asc or desc
            search: Filter accounts by name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get List of Accounts for snapshots

        Raises:
            ApiError: Bad Request Authorization error Not Found Service Unavailable ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_child_accounts_get_for_snapshots(
                sort_by=sort_by, sort_direction=sort_direction, search=search, request_options=request_options
            ),
        )

    def get_child_accounts_get_list(
        self,
        *,
        search: str | None = None,
        id_: int | None = None,
        page: int | None = 1,
        limit: int | None = 20,
        is_archived: bool | None = None,
        sort_by: SortByOrStr | None = SortBy.UPDATED_AT,
        sort_direction: SortDirectionOrStr | None = SortDirection.DESC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ChildAccountListResponse:
        """Send a ``GET`` request.

        Args:
            search: Value sent with the request.
            id_: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            is_archived: Value sent with the request.
            sort_by: Value sent with the request.
            sort_direction: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of child accounts

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_child_accounts_get_list(
                search=search,
                id_=id_,
                page=page,
                limit=limit,
                is_archived=is_archived,
                sort_by=sort_by,
                sort_direction=sort_direction,
                request_options=request_options,
            ),
        )

    def post_child_accounts_create(
        self,
        body: CreateAccountRequest | CreateAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """For getting list of products use documentation here:
        https://www.activecampaign.com/partner/api/v2/example.php?call=/api/v1/products. More detailed instructions can
        be found in Step 1 of this document: https://www.activecampaign.com/partner/api/v2/account_add_flow.php

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Account created successfully.

        Raises:
            ApiError: Bad Request Authorization error Not Found Unprocessable Content ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(self._with_raw_response.post_child_accounts_create(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ChildAccountsWithRawResponse:
        return self._with_raw_response


class AsyncChildAccounts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncChildAccountsWithRawResponse(client, server, auth)

    async def get_child_accounts_get_for_snapshots(
        self,
        *,
        sort_by: str | None = None,
        sort_direction: SortDirectionOrStr | None = None,
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAccountForSnapshotResponse:
        """Send a ``GET`` request.

        Args:
            sort_by: Field to sort by (e.g. date_time)
            sort_direction: Sort direction: asc or desc
            search: Filter accounts by name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get List of Accounts for snapshots

        Raises:
            ApiError: Bad Request Authorization error Not Found Service Unavailable ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_child_accounts_get_for_snapshots(
                sort_by=sort_by, sort_direction=sort_direction, search=search, request_options=request_options
            ),
        )

    async def get_child_accounts_get_list(
        self,
        *,
        search: str | None = None,
        id_: int | None = None,
        page: int | None = 1,
        limit: int | None = 20,
        is_archived: bool | None = None,
        sort_by: SortByOrStr | None = SortBy.UPDATED_AT,
        sort_direction: SortDirectionOrStr | None = SortDirection.DESC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ChildAccountListResponse:
        """Send a ``GET`` request.

        Args:
            search: Value sent with the request.
            id_: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            is_archived: Value sent with the request.
            sort_by: Value sent with the request.
            sort_direction: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of child accounts

        Raises:
            ApiError: Bad Request Authorization error Not Found ``error`` is ``ApiErrorResponse | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_child_accounts_get_list(
                search=search,
                id_=id_,
                page=page,
                limit=limit,
                is_archived=is_archived,
                sort_by=sort_by,
                sort_direction=sort_direction,
                request_options=request_options,
            ),
        )

    async def post_child_accounts_create(
        self,
        body: CreateAccountRequest | CreateAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """For getting list of products use documentation here:
        https://www.activecampaign.com/partner/api/v2/example.php?call=/api/v1/products. More detailed instructions can
        be found in Step 1 of this document: https://www.activecampaign.com/partner/api/v2/account_add_flow.php

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Account created successfully.

        Raises:
            ApiError: Bad Request Authorization error Not Found Unprocessable Content ``error`` is ``ApiErrorResponse |
                Any | RawError``."""
        return unwrap(await self._with_raw_response.post_child_accounts_create(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncChildAccountsWithRawResponse:
        return self._with_raw_response


class ChildAccountsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_child_accounts_get_for_snapshots(
        self,
        *,
        sort_by: str | None = None,
        sort_direction: SortDirectionOrStr | None = None,
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountForSnapshotResponse, GetChildAccountsGetForSnapshotsErrorBody]:
        """Send a ``GET`` request.

        Args:
            sort_by: Field to sort by (e.g. date_time)
            sort_direction: Sort direction: asc or desc
            search: Filter accounts by name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/child-accounts/v1/snapshots"
            ),
            query_params=[
                param[str | None]("sort_by", sort_by),
                param[SortDirectionOrStr | None]("sort_direction", sort_direction),
                param[str | None]("search", search),
            ],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[ListAccountForSnapshotResponse],
            error_mapper=get_child_accounts_get_for_snapshots_error_mapper,
            request_options=request_options,
        )

    def get_child_accounts_get_list(
        self,
        *,
        search: str | None = None,
        id_: int | None = None,
        page: int | None = 1,
        limit: int | None = 20,
        is_archived: bool | None = None,
        sort_by: SortByOrStr | None = SortBy.UPDATED_AT,
        sort_direction: SortDirectionOrStr | None = SortDirection.DESC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ChildAccountListResponse, GetChildAccountsGetListErrorBody]:
        """Send a ``GET`` request.

        Args:
            search: Value sent with the request.
            id_: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            is_archived: Value sent with the request.
            sort_by: Value sent with the request.
            sort_direction: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/child-accounts/v1/"),
            query_params=[
                param[str | None]("search", search),
                param[int | None]("id", id_),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
                param[bool | None]("is_archived", is_archived),
                param[SortByOrStr | None]("sort_by", sort_by),
                param[SortDirectionOrStr | None]("sort_direction", sort_direction),
            ],
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=json_decoder[ChildAccountListResponse],
            error_mapper=get_child_accounts_get_list_error_mapper,
            request_options=request_options,
        )

    def post_child_accounts_create(
        self,
        body: CreateAccountRequest | CreateAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostChildAccountsCreateErrorBody]:
        """For getting list of products use documentation here:
        https://www.activecampaign.com/partner/api/v2/example.php?call=/api/v1/products. More detailed instructions can
        be found in Step 1 of this document: https://www.activecampaign.com/partner/api/v2/account_add_flow.php

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/child-accounts/v1/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateAccountRequest | CreateAccountRequestDict](body),
            auth_scheme=AnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=empty_response,
            error_mapper=post_child_accounts_create_error_mapper,
            request_options=request_options,
        )


class AsyncChildAccountsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_child_accounts_get_for_snapshots(
        self,
        *,
        sort_by: str | None = None,
        sort_direction: SortDirectionOrStr | None = None,
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountForSnapshotResponse, GetChildAccountsGetForSnapshotsErrorBody]:
        """Send a ``GET`` request.

        Args:
            sort_by: Field to sort by (e.g. date_time)
            sort_direction: Sort direction: asc or desc
            search: Filter accounts by name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api(
                "/api/child-accounts/v1/snapshots"
            ),
            query_params=[
                param[str | None]("sort_by", sort_by),
                param[SortDirectionOrStr | None]("sort_direction", sort_direction),
                param[str | None]("search", search),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[ListAccountForSnapshotResponse],
            error_mapper=get_child_accounts_get_for_snapshots_error_mapper,
            request_options=request_options,
        )

    async def get_child_accounts_get_list(
        self,
        *,
        search: str | None = None,
        id_: int | None = None,
        page: int | None = 1,
        limit: int | None = 20,
        is_archived: bool | None = None,
        sort_by: SortByOrStr | None = SortBy.UPDATED_AT,
        sort_direction: SortDirectionOrStr | None = SortDirection.DESC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ChildAccountListResponse, GetChildAccountsGetListErrorBody]:
        """Send a ``GET`` request.

        Args:
            search: Value sent with the request.
            id_: Value sent with the request.
            page: Value sent with the request.
            limit: Value sent with the request.
            is_archived: Value sent with the request.
            sort_by: Value sent with the request.
            sort_direction: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/child-accounts/v1/"),
            query_params=[
                param[str | None]("search", search),
                param[int | None]("id", id_),
                param[int | None]("page", page),
                param[int | None]("limit", limit),
                param[bool | None]("is_archived", is_archived),
                param[SortByOrStr | None]("sort_by", sort_by),
                param[SortDirectionOrStr | None]("sort_direction", sort_direction),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_json_decoder[ChildAccountListResponse],
            error_mapper=get_child_accounts_get_list_error_mapper,
            request_options=request_options,
        )

    async def post_child_accounts_create(
        self,
        body: CreateAccountRequest | CreateAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostChildAccountsCreateErrorBody]:
        """For getting list of products use documentation here:
        https://www.activecampaign.com/partner/api/v2/example.php?call=/api/v1/products. More detailed instructions can
        be found in Step 1 of this document: https://www.activecampaign.com/partner/api/v2/account_add_flow.php

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_partners_ai_customization_documents_api("/api/child-accounts/v1/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateAccountRequest | CreateAccountRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.partner_api_key, self._auth.partner_jwt_bearer_auth),
            decoder=async_empty_response,
            error_mapper=post_child_accounts_create_error_mapper,
            request_options=request_options,
        )

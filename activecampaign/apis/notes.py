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
from ..errors.create_a_note_error import CreateANoteErrorBody, create_a_note_error_mapper
from ..errors.delete_note_error import DeleteNoteErrorBody, delete_note_error_mapper
from ..errors.retrieve_a_note_error import RetrieveANoteErrorBody, retrieve_a_note_error_mapper
from ..errors.update_a_note_error import UpdateANoteErrorBody, update_a_note_error_mapper
from ..models.notes_request import NotesRequest, NotesRequestDict
from ..models.notes_request_update_a_note import NotesRequestUpdateANote, NotesRequestUpdateANoteDict
from ..models.notes_response import NotesResponse
from ..models.notes_response_create_a_note import NotesResponseCreateANote
from ..models.notes_response_retrieve_a_note import NotesResponseRetrieveANote
from ..models.notes_response_update_a_note import NotesResponseUpdateANote
from ..server.server import Server


class Notes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NotesWithRawResponse(client, server, auth)

    def create_a_note(
        self,
        *,
        body: NotesRequest | NotesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NotesResponseCreateANote:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.create_a_note(body=body, request_options=request_options))

    def delete_note(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the note to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Notes403ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_note(id_, request_options=request_options))

    def retrieve_a_note(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> NotesResponseRetrieveANote:
        """Send a ``GET`` request.

        Args:
            id_: ID of the note to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_note(id_, request_options=request_options))

    def retrieve_list_of_all_notes(self, *, request_options: RequestOptionsOrDict | None = None) -> NotesResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.retrieve_list_of_all_notes(request_options=request_options))

    def update_a_note(
        self,
        id_: str,
        *,
        body: NotesRequestUpdateANote | NotesRequestUpdateANoteDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> NotesResponseUpdateANote:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the note to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Notes403ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.update_a_note(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> NotesWithRawResponse:
        return self._with_raw_response


class AsyncNotes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNotesWithRawResponse(client, server, auth)

    async def create_a_note(
        self,
        *,
        body: NotesRequest | NotesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NotesResponseCreateANote:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.create_a_note(body=body, request_options=request_options))

    async def delete_note(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the note to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Notes403ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_note(id_, request_options=request_options))

    async def retrieve_a_note(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> NotesResponseRetrieveANote:
        """Send a ``GET`` request.

        Args:
            id_: ID of the note to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_note(id_, request_options=request_options))

    async def retrieve_list_of_all_notes(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> NotesResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.retrieve_list_of_all_notes(request_options=request_options))

    async def update_a_note(
        self,
        id_: str,
        *,
        body: NotesRequestUpdateANote | NotesRequestUpdateANoteDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> NotesResponseUpdateANote:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the note to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Notes403ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.update_a_note(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncNotesWithRawResponse:
        return self._with_raw_response


class NotesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_a_note(
        self,
        *,
        body: NotesRequest | NotesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[NotesResponseCreateANote, CreateANoteErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/notes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[NotesRequest | NotesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[NotesResponseCreateANote],
            error_mapper=create_a_note_error_mapper,
            request_options=request_options,
        )

    def delete_note(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteNoteErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the note to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/notes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_note_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_note(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[NotesResponseRetrieveANote, RetrieveANoteErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the note to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/notes/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[NotesResponseRetrieveANote],
            error_mapper=retrieve_a_note_error_mapper,
            request_options=request_options,
        )

    def retrieve_list_of_all_notes(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[NotesResponse, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/notes"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[NotesResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_a_note(
        self,
        id_: str,
        *,
        body: NotesRequestUpdateANote | NotesRequestUpdateANoteDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[NotesResponseUpdateANote, UpdateANoteErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the note to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/notes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[NotesRequestUpdateANote | NotesRequestUpdateANoteDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[NotesResponseUpdateANote],
            error_mapper=update_a_note_error_mapper,
            request_options=request_options,
        )


class AsyncNotesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_a_note(
        self,
        *,
        body: NotesRequest | NotesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[NotesResponseCreateANote, CreateANoteErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/notes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[NotesRequest | NotesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[NotesResponseCreateANote],
            error_mapper=create_a_note_error_mapper,
            request_options=request_options,
        )

    async def delete_note(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteNoteErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the note to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/notes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_note_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_note(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[NotesResponseRetrieveANote, RetrieveANoteErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the note to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/notes/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[NotesResponseRetrieveANote],
            error_mapper=retrieve_a_note_error_mapper,
            request_options=request_options,
        )

    async def retrieve_list_of_all_notes(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[NotesResponse, RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/notes"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[NotesResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_a_note(
        self,
        id_: str,
        *,
        body: NotesRequestUpdateANote | NotesRequestUpdateANoteDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[NotesResponseUpdateANote, UpdateANoteErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the note to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/notes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[NotesRequestUpdateANote | NotesRequestUpdateANoteDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[NotesResponseUpdateANote],
            error_mapper=update_a_note_error_mapper,
            request_options=request_options,
        )

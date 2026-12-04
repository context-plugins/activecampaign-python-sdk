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
from ..errors.create_a_contact_custom_field_error import (
    CreateAContactCustomFieldErrorBody,
    create_a_contact_custom_field_error_mapper,
)
from ..errors.create_a_custom_field_relationship_to_lists_error import (
    CreateACustomFieldRelationshipToListsErrorBody,
    create_a_custom_field_relationship_to_lists_error_mapper,
)
from ..errors.create_custom_field_options_error import (
    CreateCustomFieldOptionsErrorBody,
    create_custom_field_options_error_mapper,
)
from ..errors.create_fieldvalue_error import CreateFieldvalueErrorBody, create_fieldvalue_error_mapper
from ..errors.delete_a_custom_field_relationship_to_lists_error import (
    DeleteACustomFieldRelationshipToListsErrorBody,
    delete_a_custom_field_relationship_to_lists_error_mapper,
)
from ..errors.delete_a_field_error import DeleteAFieldErrorBody, delete_a_field_error_mapper
from ..errors.delete_a_fieldvalue1_error import DeleteAFieldvalue1ErrorBody, delete_a_fieldvalue1_error_mapper
from ..errors.list_all_custom_field_values_error import (
    ListAllCustomFieldValuesErrorBody,
    list_all_custom_field_values_error_mapper,
)
from ..errors.retrieve_a_custom_field_contact_error import (
    RetrieveACustomFieldContactErrorBody,
    retrieve_a_custom_field_contact_error_mapper,
)
from ..errors.retrieve_a_fieldvalues_error import RetrieveAFieldvaluesErrorBody, retrieve_a_fieldvalues_error_mapper
from ..errors.update_a_custom_field_value_for_contact_error import (
    UpdateACustomFieldValueForContactErrorBody,
    update_a_custom_field_value_for_contact_error_mapper,
)
from ..errors.update_a_field_error import UpdateAFieldErrorBody, update_a_field_error_mapper
from ..models.field_option_bulk_request import FieldOptionBulkRequest, FieldOptionBulkRequestDict
from ..models.field_option_bulk_response import FieldOptionBulkResponse
from ..models.field_rels_request import FieldRelsRequest, FieldRelsRequestDict
from ..models.field_rels_response import FieldRelsResponse
from ..models.field_values_request import FieldValuesRequest, FieldValuesRequestDict
from ..models.field_values_request_update_a_custom_field_value_for_contact import (
    FieldValuesRequestUpdateACustomFieldValueForContact,
    FieldValuesRequestUpdateACustomFieldValueForContactDict,
)
from ..models.field_values_response import FieldValuesResponse
from ..models.field_values_response_list_all_custom_field_values import FieldValuesResponseListAllCustomFieldValues
from ..models.field_values_response_retrieve_a_fieldvalues import FieldValuesResponseRetrieveAFieldvalues
from ..models.field_values_response_update_a_custom_field_value_for_contact import (
    FieldValuesResponseUpdateACustomFieldValueForContact,
)
from ..models.fields_request import FieldsRequest, FieldsRequestDict
from ..models.fields_request_update_a_field import FieldsRequestUpdateAField, FieldsRequestUpdateAFieldDict
from ..models.fields_response import FieldsResponse
from ..models.fields_response_retrieve_a_custom_field_contact import FieldsResponseRetrieveACustomFieldContact
from ..models.fields_response_update_a_field import FieldsResponseUpdateAField
from ..server.server import Server


class Fields:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FieldsWithRawResponse(client, server, auth)

    def create_a_contact_custom_field(
        self,
        *,
        body: FieldsRequest | FieldsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FieldsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 403 422 ``error`` is ``Fields403ErrorModel | FieldsResponseCreateAContactCustomFieldOneOf |
                RawError``."""
        return unwrap(self._with_raw_response.create_a_contact_custom_field(body=body, request_options=request_options))

    def create_a_custom_field_relationship_to_lists(
        self,
        *,
        body: FieldRelsRequest | FieldRelsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FieldRelsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 403 ``error`` is ``FieldRels403ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.create_a_custom_field_relationship_to_lists(
                body=body, request_options=request_options
            ),
        )

    def create_custom_field_options(
        self,
        *,
        body: FieldOptionBulkRequest | FieldOptionBulkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FieldOptionBulkResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 422 ``error`` is ``FieldOptionBulk422ErrorCreateCustomFieldOptions | RawError``."""
        return unwrap(self._with_raw_response.create_custom_field_options(body=body, request_options=request_options))

    def create_fieldvalue(
        self,
        *,
        body: FieldValuesRequest | FieldValuesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FieldValuesResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``FieldValues403ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.create_fieldvalue(body=body, request_options=request_options))

    def delete_a_custom_field_relationship_to_lists(
        self, field_rel_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            field_rel_id: Field relationship ID to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``FieldRels403ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.delete_a_custom_field_relationship_to_lists(
                field_rel_id, request_options=request_options
            ),
        )

    def delete_a_field(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the field option to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Fields404ErrorDeleteAField | RawError``."""
        return unwrap(self._with_raw_response.delete_a_field(id_, request_options=request_options))

    def delete_a_fieldvalue_1(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the fieldValue to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``FieldValues403ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_fieldvalue_1(id_, request_options=request_options))

    def list_all_custom_field_values(
        self,
        *,
        filters_fieldid: str | None = None,
        filters_val: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FieldValuesResponseListAllCustomFieldValues:
        """Send a ``GET`` request.

        Args:
            filters_fieldid: ID of the field the value belongs to.
            filters_val: Value of the custom field for a specific contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_custom_field_values(
                filters_fieldid=filters_fieldid, filters_val=filters_val, request_options=request_options
            ),
        )

    def retrieve_a_custom_field_contact(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> FieldsResponseRetrieveACustomFieldContact:
        """Send a ``GET`` request.

        Args:
            id_: ID of the field to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_custom_field_contact(id_, request_options=request_options))

    def retrieve_a_fieldvalues(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FieldValuesResponseRetrieveAFieldvalues:
        """Send a ``GET`` request.

        Args:
            id_: ID of the fieldValue to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``FieldValues403ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_fieldvalues(id_, request_options=request_options))

    def retrieve_fields(
        self,
        *,
        limit: int | None = 100,
        filters_perstag: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FieldsResponse:
        """Send a ``GET`` request.

        Args:
            limit: The number of fields returned per request.
            filters_perstag: The custom field's persistant tag to filter by (Ex: CUSTOMER_GROUP)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.retrieve_fields(
                limit=limit, filters_perstag=filters_perstag, request_options=request_options
            ),
        )

    def update_a_custom_field_value_for_contact(
        self,
        id_: str,
        *,
        body: (
            FieldValuesRequestUpdateACustomFieldValueForContact
            | FieldValuesRequestUpdateACustomFieldValueForContactDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FieldValuesResponseUpdateACustomFieldValueForContact:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the fieldValue to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.update_a_custom_field_value_for_contact(
                id_, body=body, request_options=request_options
            ),
        )

    def update_a_field(
        self,
        id_: int,
        *,
        body: FieldsRequestUpdateAField | FieldsRequestUpdateAFieldDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FieldsResponseUpdateAField:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Fields403ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.update_a_field(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> FieldsWithRawResponse:
        return self._with_raw_response


class AsyncFields:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFieldsWithRawResponse(client, server, auth)

    async def create_a_contact_custom_field(
        self,
        *,
        body: FieldsRequest | FieldsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FieldsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 403 422 ``error`` is ``Fields403ErrorModel | FieldsResponseCreateAContactCustomFieldOneOf |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_a_contact_custom_field(body=body, request_options=request_options)
        )

    async def create_a_custom_field_relationship_to_lists(
        self,
        *,
        body: FieldRelsRequest | FieldRelsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FieldRelsResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 403 ``error`` is ``FieldRels403ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.create_a_custom_field_relationship_to_lists(
                body=body, request_options=request_options
            ),
        )

    async def create_custom_field_options(
        self,
        *,
        body: FieldOptionBulkRequest | FieldOptionBulkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FieldOptionBulkResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 422 ``error`` is ``FieldOptionBulk422ErrorCreateCustomFieldOptions | RawError``."""
        return unwrap(
            await self._with_raw_response.create_custom_field_options(body=body, request_options=request_options)
        )

    async def create_fieldvalue(
        self,
        *,
        body: FieldValuesRequest | FieldValuesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FieldValuesResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``FieldValues403ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.create_fieldvalue(body=body, request_options=request_options))

    async def delete_a_custom_field_relationship_to_lists(
        self, field_rel_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            field_rel_id: Field relationship ID to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``FieldRels403ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_a_custom_field_relationship_to_lists(
                field_rel_id, request_options=request_options
            ),
        )

    async def delete_a_field(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the field option to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Fields404ErrorDeleteAField | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_field(id_, request_options=request_options))

    async def delete_a_fieldvalue_1(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the fieldValue to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``FieldValues403ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_fieldvalue_1(id_, request_options=request_options))

    async def list_all_custom_field_values(
        self,
        *,
        filters_fieldid: str | None = None,
        filters_val: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FieldValuesResponseListAllCustomFieldValues:
        """Send a ``GET`` request.

        Args:
            filters_fieldid: ID of the field the value belongs to.
            filters_val: Value of the custom field for a specific contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_custom_field_values(
                filters_fieldid=filters_fieldid, filters_val=filters_val, request_options=request_options
            ),
        )

    async def retrieve_a_custom_field_contact(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FieldsResponseRetrieveACustomFieldContact:
        """Send a ``GET`` request.

        Args:
            id_: ID of the field to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_a_custom_field_contact(id_, request_options=request_options)
        )

    async def retrieve_a_fieldvalues(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FieldValuesResponseRetrieveAFieldvalues:
        """Send a ``GET`` request.

        Args:
            id_: ID of the fieldValue to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``FieldValues403ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_fieldvalues(id_, request_options=request_options))

    async def retrieve_fields(
        self,
        *,
        limit: int | None = 100,
        filters_perstag: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FieldsResponse:
        """Send a ``GET`` request.

        Args:
            limit: The number of fields returned per request.
            filters_perstag: The custom field's persistant tag to filter by (Ex: CUSTOMER_GROUP)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_fields(
                limit=limit, filters_perstag=filters_perstag, request_options=request_options
            ),
        )

    async def update_a_custom_field_value_for_contact(
        self,
        id_: str,
        *,
        body: (
            FieldValuesRequestUpdateACustomFieldValueForContact
            | FieldValuesRequestUpdateACustomFieldValueForContactDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FieldValuesResponseUpdateACustomFieldValueForContact:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the fieldValue to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_custom_field_value_for_contact(
                id_, body=body, request_options=request_options
            ),
        )

    async def update_a_field(
        self,
        id_: int,
        *,
        body: FieldsRequestUpdateAField | FieldsRequestUpdateAFieldDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FieldsResponseUpdateAField:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Fields403ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.update_a_field(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFieldsWithRawResponse:
        return self._with_raw_response


class FieldsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_a_contact_custom_field(
        self,
        *,
        body: FieldsRequest | FieldsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldsResponse, CreateAContactCustomFieldErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/fields"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldsRequest | FieldsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[FieldsResponse],
            error_mapper=create_a_contact_custom_field_error_mapper,
            request_options=request_options,
        )

    def create_a_custom_field_relationship_to_lists(
        self,
        *,
        body: FieldRelsRequest | FieldRelsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldRelsResponse, CreateACustomFieldRelationshipToListsErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/fieldRels"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldRelsRequest | FieldRelsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[FieldRelsResponse],
            error_mapper=create_a_custom_field_relationship_to_lists_error_mapper,
            request_options=request_options,
        )

    def create_custom_field_options(
        self,
        *,
        body: FieldOptionBulkRequest | FieldOptionBulkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldOptionBulkResponse, CreateCustomFieldOptionsErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/fieldOption/bulk"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldOptionBulkRequest | FieldOptionBulkRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[FieldOptionBulkResponse],
            error_mapper=create_custom_field_options_error_mapper,
            request_options=request_options,
        )

    def create_fieldvalue(
        self,
        *,
        body: FieldValuesRequest | FieldValuesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldValuesResponse, CreateFieldvalueErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/fieldValues"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldValuesRequest | FieldValuesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[FieldValuesResponse],
            error_mapper=create_fieldvalue_error_mapper,
            request_options=request_options,
        )

    def delete_a_custom_field_relationship_to_lists(
        self, field_rel_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteACustomFieldRelationshipToListsErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            field_rel_id: Field relationship ID to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/fieldRels/{fieldRelId}"),
            path_params=[param[int]("fieldRelId", field_rel_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_a_custom_field_relationship_to_lists_error_mapper,
            request_options=request_options,
        )

    def delete_a_field(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAFieldErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the field option to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/fields/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_a_field_error_mapper,
            request_options=request_options,
        )

    def delete_a_fieldvalue_1(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAFieldvalue1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the fieldValue to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/fieldValues/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_a_fieldvalue1_error_mapper,
            request_options=request_options,
        )

    def list_all_custom_field_values(
        self,
        *,
        filters_fieldid: str | None = None,
        filters_val: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldValuesResponseListAllCustomFieldValues, ListAllCustomFieldValuesErrorBody]:
        """Send a ``GET`` request.

        Args:
            filters_fieldid: ID of the field the value belongs to.
            filters_val: Value of the custom field for a specific contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/fieldValues"),
            query_params=[
                param[str | None]("filters[fieldid]", filters_fieldid),
                param[str | None]("filters[val]", filters_val),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[FieldValuesResponseListAllCustomFieldValues],
            error_mapper=list_all_custom_field_values_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_custom_field_contact(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FieldsResponseRetrieveACustomFieldContact, RetrieveACustomFieldContactErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the field to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/fields/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[FieldsResponseRetrieveACustomFieldContact],
            error_mapper=retrieve_a_custom_field_contact_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_fieldvalues(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FieldValuesResponseRetrieveAFieldvalues, RetrieveAFieldvaluesErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the fieldValue to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/fieldValues/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[FieldValuesResponseRetrieveAFieldvalues],
            error_mapper=retrieve_a_fieldvalues_error_mapper,
            request_options=request_options,
        )

    def retrieve_fields(
        self,
        *,
        limit: int | None = 100,
        filters_perstag: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldsResponse, RawError]:
        """Send a ``GET`` request.

        Args:
            limit: The number of fields returned per request.
            filters_perstag: The custom field's persistant tag to filter by (Ex: CUSTOMER_GROUP)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/fields"),
            query_params=[param[int | None]("limit", limit), param[str | None]("filters[perstag]", filters_perstag)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[FieldsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_a_custom_field_value_for_contact(
        self,
        id_: str,
        *,
        body: (
            FieldValuesRequestUpdateACustomFieldValueForContact
            | FieldValuesRequestUpdateACustomFieldValueForContactDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldValuesResponseUpdateACustomFieldValueForContact, UpdateACustomFieldValueForContactErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the fieldValue to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/fieldValues/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FieldValuesRequestUpdateACustomFieldValueForContact
                    | FieldValuesRequestUpdateACustomFieldValueForContactDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[FieldValuesResponseUpdateACustomFieldValueForContact],
            error_mapper=update_a_custom_field_value_for_contact_error_mapper,
            request_options=request_options,
        )

    def update_a_field(
        self,
        id_: int,
        *,
        body: FieldsRequestUpdateAField | FieldsRequestUpdateAFieldDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldsResponseUpdateAField, UpdateAFieldErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/fields/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldsRequestUpdateAField | FieldsRequestUpdateAFieldDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[FieldsResponseUpdateAField],
            error_mapper=update_a_field_error_mapper,
            request_options=request_options,
        )


class AsyncFieldsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_a_contact_custom_field(
        self,
        *,
        body: FieldsRequest | FieldsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldsResponse, CreateAContactCustomFieldErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/fields"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldsRequest | FieldsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[FieldsResponse],
            error_mapper=create_a_contact_custom_field_error_mapper,
            request_options=request_options,
        )

    async def create_a_custom_field_relationship_to_lists(
        self,
        *,
        body: FieldRelsRequest | FieldRelsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldRelsResponse, CreateACustomFieldRelationshipToListsErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/fieldRels"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldRelsRequest | FieldRelsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[FieldRelsResponse],
            error_mapper=create_a_custom_field_relationship_to_lists_error_mapper,
            request_options=request_options,
        )

    async def create_custom_field_options(
        self,
        *,
        body: FieldOptionBulkRequest | FieldOptionBulkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldOptionBulkResponse, CreateCustomFieldOptionsErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/fieldOption/bulk"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldOptionBulkRequest | FieldOptionBulkRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[FieldOptionBulkResponse],
            error_mapper=create_custom_field_options_error_mapper,
            request_options=request_options,
        )

    async def create_fieldvalue(
        self,
        *,
        body: FieldValuesRequest | FieldValuesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldValuesResponse, CreateFieldvalueErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/fieldValues"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldValuesRequest | FieldValuesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[FieldValuesResponse],
            error_mapper=create_fieldvalue_error_mapper,
            request_options=request_options,
        )

    async def delete_a_custom_field_relationship_to_lists(
        self, field_rel_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteACustomFieldRelationshipToListsErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            field_rel_id: Field relationship ID to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/fieldRels/{fieldRelId}"),
            path_params=[param[int]("fieldRelId", field_rel_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_a_custom_field_relationship_to_lists_error_mapper,
            request_options=request_options,
        )

    async def delete_a_field(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAFieldErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the field option to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/fields/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_a_field_error_mapper,
            request_options=request_options,
        )

    async def delete_a_fieldvalue_1(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAFieldvalue1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the fieldValue to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/fieldValues/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_a_fieldvalue1_error_mapper,
            request_options=request_options,
        )

    async def list_all_custom_field_values(
        self,
        *,
        filters_fieldid: str | None = None,
        filters_val: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldValuesResponseListAllCustomFieldValues, ListAllCustomFieldValuesErrorBody]:
        """Send a ``GET`` request.

        Args:
            filters_fieldid: ID of the field the value belongs to.
            filters_val: Value of the custom field for a specific contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/fieldValues"),
            query_params=[
                param[str | None]("filters[fieldid]", filters_fieldid),
                param[str | None]("filters[val]", filters_val),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[FieldValuesResponseListAllCustomFieldValues],
            error_mapper=list_all_custom_field_values_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_custom_field_contact(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FieldsResponseRetrieveACustomFieldContact, RetrieveACustomFieldContactErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the field to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/fields/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[FieldsResponseRetrieveACustomFieldContact],
            error_mapper=retrieve_a_custom_field_contact_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_fieldvalues(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FieldValuesResponseRetrieveAFieldvalues, RetrieveAFieldvaluesErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the fieldValue to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/fieldValues/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[FieldValuesResponseRetrieveAFieldvalues],
            error_mapper=retrieve_a_fieldvalues_error_mapper,
            request_options=request_options,
        )

    async def retrieve_fields(
        self,
        *,
        limit: int | None = 100,
        filters_perstag: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldsResponse, RawError]:
        """Send a ``GET`` request.

        Args:
            limit: The number of fields returned per request.
            filters_perstag: The custom field's persistant tag to filter by (Ex: CUSTOMER_GROUP)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/fields"),
            query_params=[param[int | None]("limit", limit), param[str | None]("filters[perstag]", filters_perstag)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[FieldsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_a_custom_field_value_for_contact(
        self,
        id_: str,
        *,
        body: (
            FieldValuesRequestUpdateACustomFieldValueForContact
            | FieldValuesRequestUpdateACustomFieldValueForContactDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldValuesResponseUpdateACustomFieldValueForContact, UpdateACustomFieldValueForContactErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the fieldValue to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/fieldValues/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FieldValuesRequestUpdateACustomFieldValueForContact
                    | FieldValuesRequestUpdateACustomFieldValueForContactDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[FieldValuesResponseUpdateACustomFieldValueForContact],
            error_mapper=update_a_custom_field_value_for_contact_error_mapper,
            request_options=request_options,
        )

    async def update_a_field(
        self,
        id_: int,
        *,
        body: FieldsRequestUpdateAField | FieldsRequestUpdateAFieldDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldsResponseUpdateAField, UpdateAFieldErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/fields/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldsRequestUpdateAField | FieldsRequestUpdateAFieldDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[FieldsResponseUpdateAField],
            error_mapper=update_a_field_error_mapper,
            request_options=request_options,
        )

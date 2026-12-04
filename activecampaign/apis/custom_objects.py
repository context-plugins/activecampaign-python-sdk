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
from ..errors.create_a_child_schema_error import CreateAChildSchemaErrorBody, create_a_child_schema_error_mapper
from ..errors.create_a_public_schema_error import CreateAPublicSchemaErrorBody, create_a_public_schema_error_mapper
from ..errors.create_a_schema_error import CreateASchemaErrorBody, create_a_schema_error_mapper
from ..errors.create_or_update_record_error import CreateOrUpdateRecordErrorBody, create_or_update_record_error_mapper
from ..errors.delete_a_record_by_external_id_error import (
    DeleteARecordByExternalIdErrorBody,
    delete_a_record_by_external_id_error_mapper,
)
from ..errors.delete_a_record_error import DeleteARecordErrorBody, delete_a_record_error_mapper
from ..errors.delete_a_schema_error import DeleteASchemaErrorBody, delete_a_schema_error_mapper
from ..errors.get_a_single_record_error import GetASingleRecordErrorBody, get_a_single_record_error_mapper
from ..errors.list_all_schemas_error import ListAllSchemasErrorBody, list_all_schemas_error_mapper
from ..errors.list_records_created_from_a_schema_error import (
    ListRecordsCreatedFromASchemaErrorBody,
    list_records_created_from_a_schema_error_mapper,
)
from ..errors.retrieve_a_schema_error import RetrieveASchemaErrorBody, retrieve_a_schema_error_mapper
from ..errors.update_a_schema_error import UpdateASchemaErrorBody, update_a_schema_error_mapper
from ..models.custom_objects_records_request import CustomObjectsRecordsRequest, CustomObjectsRecordsRequestDict
from ..models.custom_objects_records_response import CustomObjectsRecordsResponse
from ..models.custom_objects_records_response_create_or_update_record import (
    CustomObjectsRecordsResponseCreateOrUpdateRecord,
)
from ..models.custom_objects_records_response_get_a_single_record import CustomObjectsRecordsResponseGetASingleRecord
from ..models.custom_objects_schemas_child_response import CustomObjectsSchemasChildResponse
from ..models.custom_objects_schemas_public_request import (
    CustomObjectsSchemasPublicRequest,
    CustomObjectsSchemasPublicRequestDict,
)
from ..models.custom_objects_schemas_public_response import CustomObjectsSchemasPublicResponse
from ..models.custom_objects_schemas_request import CustomObjectsSchemasRequest, CustomObjectsSchemasRequestDict
from ..models.custom_objects_schemas_request_update_a_schema import (
    CustomObjectsSchemasRequestUpdateASchema,
    CustomObjectsSchemasRequestUpdateASchemaDict,
)
from ..models.custom_objects_schemas_response import CustomObjectsSchemasResponse
from ..models.custom_objects_schemas_response_update_a_schema import CustomObjectsSchemasResponseUpdateASchema
from ..models.custom_objects_schemas_response_with_schema import CustomObjectsSchemasResponseWithSchema
from ..models.unions.custom_objects_schemas_fields_response_delete_a_field1 import (
    CustomObjectsSchemasFieldsResponseDeleteAField1,
)
from ..server.server import Server


class CustomObjects:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomObjectsWithRawResponse(client, server, auth)

    def create_a_child_schema(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CustomObjectsSchemasChildResponse:
        """Send a ``POST`` request.

        Args:
            id_: Id of the parent schema the new child schema will extend
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.create_a_child_schema(id_, request_options=request_options))

    def create_a_public_schema(
        self,
        *,
        body: CustomObjectsSchemasPublicRequest | CustomObjectsSchemasPublicRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomObjectsSchemasPublicResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.create_a_public_schema(body=body, request_options=request_options))

    def create_a_schema(
        self,
        *,
        body: CustomObjectsSchemasRequest | CustomObjectsSchemasRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomObjectsSchemasResponseWithSchema:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 422 ``error`` is ``CustomObjectsSchemasResponseCreateASchema | RawError``."""
        return unwrap(self._with_raw_response.create_a_schema(body=body, request_options=request_options))

    def create_or_update_record(
        self,
        schema_id: str,
        *,
        body: CustomObjectsRecordsRequest | CustomObjectsRecordsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomObjectsRecordsResponseCreateOrUpdateRecord:
        """Send a ``POST`` request.

        Args:
            schema_id: ID of schema
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 422 ``error`` is ``CustomObjectsRecords400ErrorModel |
                CustomObjectsRecords422ErrorCreateOrUpdateRecord | RawError``."""
        return unwrap(
            self._with_raw_response.create_or_update_record(schema_id, body=body, request_options=request_options)
        )

    def delete_a_field_1(
        self,
        schema_id: str,
        field_id: str,
        *,
        show_fields: str | None = "all",
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomObjectsSchemasFieldsResponseDeleteAField1:
        """Deleting a schema field is an irreversible process.

        Assuming a valid ``202 Accepted`` response is received, any associated field data on associated records will
        immediately be unavailable to the user. There may be a small delay if record requests are in the midst of
        processing when the field delete request is issued.

        The deleted field id will *not* be immediately recycled for reuse. Users are encouraged to leverage the
        ``?showFields=all`` query parameter when programmatically creating new schema fields, to ensure field id
        uniqueness. Fields that have been deleted will contain a ``status: marked_for_deletion`` attribute.

        The field delete operation is only permitted for admin users. Field deletion is not permitted on public or child
        schemas (private schemas only).

        Args:
            schema_id: Schema ID of the field to be deleted
            field_id: Field ID of the field to be deleted
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            202

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_a_field_1(
                schema_id, field_id, show_fields=show_fields, request_options=request_options
            ),
        )

    def delete_a_record(
        self, schema_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``DELETE`` request.

        Args:
            schema_id: ID of schema
            record_id: ID of record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            202

        Raises:
            ApiError: 400 ``error`` is ``CustomObjectsRecords400ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_record(schema_id, record_id, request_options=request_options))

    def delete_a_record_by_external_id(
        self, schema_id: str, external_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``DELETE`` request.

        Args:
            schema_id: ID of schema
            external_id: External ID of record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            202

        Raises:
            ApiError: 400 ``error`` is ``CustomObjectsRecordsExternal400ErrorDeleteARecordByExternalId | RawError``."""
        return unwrap(
            self._with_raw_response.delete_a_record_by_external_id(
                schema_id, external_id, request_options=request_options
            ),
        )

    def delete_a_schema(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Send a ``DELETE`` request.

        Args:
            id_: Id of schema to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``CustomObjectsSchemas404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_schema(id_, request_options=request_options))

    def get_a_single_record(
        self, schema_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CustomObjectsRecordsResponseGetASingleRecord:
        """Send a ``GET`` request.

        Args:
            schema_id: ID of schema
            record_id: ID of record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``CustomObjectsRecords400ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_a_single_record(schema_id, record_id, request_options=request_options)
        )

    def list_all_schemas(
        self,
        *,
        limit: int | None = 20,
        offset: int | None = 0,
        orders: list[str] | None = None,
        filters: str | None = None,
        show_fields: str | None = "all",
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomObjectsSchemasResponse:
        """Retrieve all schemas available within an account.

        Users are encouraged to leverage the ``?showFields=all`` query parameter when programmatically creating new
        schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a ``status:
        marked_for_deletion`` attribute.

        Args:
            limit: The number of schemas to retrieve for each API call. Maximum value is 100.
            offset: Offset index of items to return
            orders: Array of sorting criteria to fetch items
            filters: Filters schemas by different criteria
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_schemas(
                limit=limit,
                offset=offset,
                orders=orders,
                filters=filters,
                show_fields=show_fields,
                request_options=request_options,
            ),
        )

    def list_records_created_from_a_schema(
        self,
        schema_id: str,
        *,
        limit: int | None = 20,
        offset: int | None = 0,
        filters: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomObjectsRecordsResponse:
        """Send a ``GET`` request.

        Args:
            schema_id: ID of schema
            limit: The number of records to return for each call. Maximum value is 100.
            offset: Offset index of records to return
            filters: Use ?filters[relationships.{your-contact-relationship}][eq]={contactId} to filter records to a
                specific contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 ``error`` is ``CustomObjectsRecords400ErrorModel |
                CustomObjectsRecords404ErrorListRecordsCreatedFromASchema | RawError``."""
        return unwrap(
            self._with_raw_response.list_records_created_from_a_schema(
                schema_id, limit=limit, offset=offset, filters=filters, request_options=request_options
            ),
        )

    def retrieve_a_schema(
        self, id_: str, *, show_fields: str | None = "all", request_options: RequestOptionsOrDict | None = None
    ) -> CustomObjectsSchemasResponseWithSchema:
        """Retrieve a specific schema by id.

        Users are encouraged to leverage the ``?showFields=all`` query parameter when programmatically creating new
        schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a ``status:
        marked_for_deletion`` attribute.

        Args:
            id_: Id of the Schema
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``CustomObjectsSchemas404ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.retrieve_a_schema(id_, show_fields=show_fields, request_options=request_options)
        )

    def update_a_schema(
        self,
        schema_id: str,
        *,
        show_fields: str | None = "all",
        validate_only: bool | None = False,
        body: CustomObjectsSchemasRequestUpdateASchema | CustomObjectsSchemasRequestUpdateASchemaDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomObjectsSchemasResponseUpdateASchema:
        """Make an update to a given schema.

        To delete a schema field, reference the field delete endpoint:
        https://developers.activecampaign.com/reference/delete-a-field-1

        Users are encouraged to leverage the ``?showFields=all`` query parameter when programmatically creating new
        schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a ``status:
        marked_for_deletion`` attribute.

        Args:
            schema_id: Id of Schema being updated
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            validate_only: When set to ``true`` the API will validate the schema update without saving changes
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 422 ``error`` is ``Any | CustomObjectsSchemas422ErrorUpdateASchema | RawError``."""
        return unwrap(
            self._with_raw_response.update_a_schema(
                schema_id,
                show_fields=show_fields,
                validate_only=validate_only,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> CustomObjectsWithRawResponse:
        return self._with_raw_response


class AsyncCustomObjects:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomObjectsWithRawResponse(client, server, auth)

    async def create_a_child_schema(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CustomObjectsSchemasChildResponse:
        """Send a ``POST`` request.

        Args:
            id_: Id of the parent schema the new child schema will extend
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.create_a_child_schema(id_, request_options=request_options))

    async def create_a_public_schema(
        self,
        *,
        body: CustomObjectsSchemasPublicRequest | CustomObjectsSchemasPublicRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomObjectsSchemasPublicResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.create_a_public_schema(body=body, request_options=request_options))

    async def create_a_schema(
        self,
        *,
        body: CustomObjectsSchemasRequest | CustomObjectsSchemasRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomObjectsSchemasResponseWithSchema:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 422 ``error`` is ``CustomObjectsSchemasResponseCreateASchema | RawError``."""
        return unwrap(await self._with_raw_response.create_a_schema(body=body, request_options=request_options))

    async def create_or_update_record(
        self,
        schema_id: str,
        *,
        body: CustomObjectsRecordsRequest | CustomObjectsRecordsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomObjectsRecordsResponseCreateOrUpdateRecord:
        """Send a ``POST`` request.

        Args:
            schema_id: ID of schema
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 422 ``error`` is ``CustomObjectsRecords400ErrorModel |
                CustomObjectsRecords422ErrorCreateOrUpdateRecord | RawError``."""
        return unwrap(
            await self._with_raw_response.create_or_update_record(schema_id, body=body, request_options=request_options)
        )

    async def delete_a_field_1(
        self,
        schema_id: str,
        field_id: str,
        *,
        show_fields: str | None = "all",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomObjectsSchemasFieldsResponseDeleteAField1:
        """Deleting a schema field is an irreversible process.

        Assuming a valid ``202 Accepted`` response is received, any associated field data on associated records will
        immediately be unavailable to the user. There may be a small delay if record requests are in the midst of
        processing when the field delete request is issued.

        The deleted field id will *not* be immediately recycled for reuse. Users are encouraged to leverage the
        ``?showFields=all`` query parameter when programmatically creating new schema fields, to ensure field id
        uniqueness. Fields that have been deleted will contain a ``status: marked_for_deletion`` attribute.

        The field delete operation is only permitted for admin users. Field deletion is not permitted on public or child
        schemas (private schemas only).

        Args:
            schema_id: Schema ID of the field to be deleted
            field_id: Field ID of the field to be deleted
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            202

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_a_field_1(
                schema_id, field_id, show_fields=show_fields, request_options=request_options
            ),
        )

    async def delete_a_record(
        self, schema_id: str, record_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``DELETE`` request.

        Args:
            schema_id: ID of schema
            record_id: ID of record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            202

        Raises:
            ApiError: 400 ``error`` is ``CustomObjectsRecords400ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_a_record(schema_id, record_id, request_options=request_options)
        )

    async def delete_a_record_by_external_id(
        self, schema_id: str, external_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``DELETE`` request.

        Args:
            schema_id: ID of schema
            external_id: External ID of record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            202

        Raises:
            ApiError: 400 ``error`` is ``CustomObjectsRecordsExternal400ErrorDeleteARecordByExternalId | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_a_record_by_external_id(
                schema_id, external_id, request_options=request_options
            ),
        )

    async def delete_a_schema(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """Send a ``DELETE`` request.

        Args:
            id_: Id of schema to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``CustomObjectsSchemas404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_schema(id_, request_options=request_options))

    async def get_a_single_record(
        self, schema_id: str, record_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CustomObjectsRecordsResponseGetASingleRecord:
        """Send a ``GET`` request.

        Args:
            schema_id: ID of schema
            record_id: ID of record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``CustomObjectsRecords400ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_a_single_record(schema_id, record_id, request_options=request_options)
        )

    async def list_all_schemas(
        self,
        *,
        limit: int | None = 20,
        offset: int | None = 0,
        orders: list[str] | None = None,
        filters: str | None = None,
        show_fields: str | None = "all",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomObjectsSchemasResponse:
        """Retrieve all schemas available within an account.

        Users are encouraged to leverage the ``?showFields=all`` query parameter when programmatically creating new
        schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a ``status:
        marked_for_deletion`` attribute.

        Args:
            limit: The number of schemas to retrieve for each API call. Maximum value is 100.
            offset: Offset index of items to return
            orders: Array of sorting criteria to fetch items
            filters: Filters schemas by different criteria
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_schemas(
                limit=limit,
                offset=offset,
                orders=orders,
                filters=filters,
                show_fields=show_fields,
                request_options=request_options,
            ),
        )

    async def list_records_created_from_a_schema(
        self,
        schema_id: str,
        *,
        limit: int | None = 20,
        offset: int | None = 0,
        filters: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomObjectsRecordsResponse:
        """Send a ``GET`` request.

        Args:
            schema_id: ID of schema
            limit: The number of records to return for each call. Maximum value is 100.
            offset: Offset index of records to return
            filters: Use ?filters[relationships.{your-contact-relationship}][eq]={contactId} to filter records to a
                specific contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 ``error`` is ``CustomObjectsRecords400ErrorModel |
                CustomObjectsRecords404ErrorListRecordsCreatedFromASchema | RawError``."""
        return unwrap(
            await self._with_raw_response.list_records_created_from_a_schema(
                schema_id, limit=limit, offset=offset, filters=filters, request_options=request_options
            ),
        )

    async def retrieve_a_schema(
        self, id_: str, *, show_fields: str | None = "all", request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CustomObjectsSchemasResponseWithSchema:
        """Retrieve a specific schema by id.

        Users are encouraged to leverage the ``?showFields=all`` query parameter when programmatically creating new
        schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a ``status:
        marked_for_deletion`` attribute.

        Args:
            id_: Id of the Schema
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``CustomObjectsSchemas404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_a_schema(
                id_, show_fields=show_fields, request_options=request_options
            ),
        )

    async def update_a_schema(
        self,
        schema_id: str,
        *,
        show_fields: str | None = "all",
        validate_only: bool | None = False,
        body: CustomObjectsSchemasRequestUpdateASchema | CustomObjectsSchemasRequestUpdateASchemaDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomObjectsSchemasResponseUpdateASchema:
        """Make an update to a given schema.

        To delete a schema field, reference the field delete endpoint:
        https://developers.activecampaign.com/reference/delete-a-field-1

        Users are encouraged to leverage the ``?showFields=all`` query parameter when programmatically creating new
        schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a ``status:
        marked_for_deletion`` attribute.

        Args:
            schema_id: Id of Schema being updated
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            validate_only: When set to ``true`` the API will validate the schema update without saving changes
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 422 ``error`` is ``Any | CustomObjectsSchemas422ErrorUpdateASchema | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_schema(
                schema_id,
                show_fields=show_fields,
                validate_only=validate_only,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCustomObjectsWithRawResponse:
        return self._with_raw_response


class CustomObjectsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_a_child_schema(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CustomObjectsSchemasChildResponse, CreateAChildSchemaErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: Id of the parent schema the new child schema will extend
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/customObjects/schemas/{id}/child"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CustomObjectsSchemasChildResponse],
            error_mapper=create_a_child_schema_error_mapper,
            request_options=request_options,
        )

    def create_a_public_schema(
        self,
        *,
        body: CustomObjectsSchemasPublicRequest | CustomObjectsSchemasPublicRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsSchemasPublicResponse, CreateAPublicSchemaErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/customObjects/schemas/public"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomObjectsSchemasPublicRequest | CustomObjectsSchemasPublicRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CustomObjectsSchemasPublicResponse],
            error_mapper=create_a_public_schema_error_mapper,
            request_options=request_options,
        )

    def create_a_schema(
        self,
        *,
        body: CustomObjectsSchemasRequest | CustomObjectsSchemasRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsSchemasResponseWithSchema, CreateASchemaErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/customObjects/schemas"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomObjectsSchemasRequest | CustomObjectsSchemasRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CustomObjectsSchemasResponseWithSchema],
            error_mapper=create_a_schema_error_mapper,
            request_options=request_options,
        )

    def create_or_update_record(
        self,
        schema_id: str,
        *,
        body: CustomObjectsRecordsRequest | CustomObjectsRecordsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsRecordsResponseCreateOrUpdateRecord, CreateOrUpdateRecordErrorBody]:
        """Send a ``POST`` request.

        Args:
            schema_id: ID of schema
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/customObjects/records/{schemaId}"),
            path_params=[param[str]("schemaId", schema_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomObjectsRecordsRequest | CustomObjectsRecordsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CustomObjectsRecordsResponseCreateOrUpdateRecord],
            error_mapper=create_or_update_record_error_mapper,
            request_options=request_options,
        )

    def delete_a_field_1(
        self,
        schema_id: str,
        field_id: str,
        *,
        show_fields: str | None = "all",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsSchemasFieldsResponseDeleteAField1, RawError]:
        """Deleting a schema field is an irreversible process.

        Assuming a valid ``202 Accepted`` response is received, any associated field data on associated records will
        immediately be unavailable to the user. There may be a small delay if record requests are in the midst of
        processing when the field delete request is issued.

        The deleted field id will *not* be immediately recycled for reuse. Users are encouraged to leverage the
        ``?showFields=all`` query parameter when programmatically creating new schema fields, to ensure field id
        uniqueness. Fields that have been deleted will contain a ``status: marked_for_deletion`` attribute.

        The field delete operation is only permitted for admin users. Field deletion is not permitted on public or child
        schemas (private schemas only).

        Args:
            schema_id: Schema ID of the field to be deleted
            field_id: Field ID of the field to be deleted
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/customObjects/schemas/{schemaId}/fields/{fieldId}"),
            path_params=[param[str]("schemaId", schema_id), param[str]("fieldId", field_id)],
            query_params=[param[str | None]("showFields", show_fields)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CustomObjectsSchemasFieldsResponseDeleteAField1],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_a_record(
        self, schema_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, DeleteARecordErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            schema_id: ID of schema
            record_id: ID of record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/customObjects/records/{schemaId}/{recordId}"),
            path_params=[param[str]("schemaId", schema_id), param[str]("recordId", record_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=delete_a_record_error_mapper,
            request_options=request_options,
        )

    def delete_a_record_by_external_id(
        self, schema_id: str, external_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, DeleteARecordByExternalIdErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            schema_id: ID of schema
            external_id: External ID of record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/customObjects/records/{schemaId}/external/{externalId}"),
            path_params=[param[str]("schemaId", schema_id), param[str]("externalId", external_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=delete_a_record_by_external_id_error_mapper,
            request_options=request_options,
        )

    def delete_a_schema(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, DeleteASchemaErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: Id of schema to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/customObjects/schemas/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=delete_a_schema_error_mapper,
            request_options=request_options,
        )

    def get_a_single_record(
        self, schema_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CustomObjectsRecordsResponseGetASingleRecord, GetASingleRecordErrorBody]:
        """Send a ``GET`` request.

        Args:
            schema_id: ID of schema
            record_id: ID of record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/customObjects/records/{schemaId}/{recordId}"),
            path_params=[param[str]("schemaId", schema_id), param[str]("recordId", record_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CustomObjectsRecordsResponseGetASingleRecord],
            error_mapper=get_a_single_record_error_mapper,
            request_options=request_options,
        )

    def list_all_schemas(
        self,
        *,
        limit: int | None = 20,
        offset: int | None = 0,
        orders: list[str] | None = None,
        filters: str | None = None,
        show_fields: str | None = "all",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsSchemasResponse, ListAllSchemasErrorBody]:
        """Retrieve all schemas available within an account.

        Users are encouraged to leverage the ``?showFields=all`` query parameter when programmatically creating new
        schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a ``status:
        marked_for_deletion`` attribute.

        Args:
            limit: The number of schemas to retrieve for each API call. Maximum value is 100.
            offset: Offset index of items to return
            orders: Array of sorting criteria to fetch items
            filters: Filters schemas by different criteria
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/customObjects/schemas"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[list[str] | None]("orders", orders),
                param[str | None]("filters", filters),
                param[str | None]("showFields", show_fields),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CustomObjectsSchemasResponse],
            error_mapper=list_all_schemas_error_mapper,
            request_options=request_options,
        )

    def list_records_created_from_a_schema(
        self,
        schema_id: str,
        *,
        limit: int | None = 20,
        offset: int | None = 0,
        filters: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsRecordsResponse, ListRecordsCreatedFromASchemaErrorBody]:
        """Send a ``GET`` request.

        Args:
            schema_id: ID of schema
            limit: The number of records to return for each call. Maximum value is 100.
            offset: Offset index of records to return
            filters: Use ?filters[relationships.{your-contact-relationship}][eq]={contactId} to filter records to a
                specific contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/customObjects/records/{schemaId}"),
            path_params=[param[str]("schemaId", schema_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[list[str] | None]("filters", filters),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CustomObjectsRecordsResponse],
            error_mapper=list_records_created_from_a_schema_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_schema(
        self, id_: str, *, show_fields: str | None = "all", request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CustomObjectsSchemasResponseWithSchema, RetrieveASchemaErrorBody]:
        """Retrieve a specific schema by id.

        Users are encouraged to leverage the ``?showFields=all`` query parameter when programmatically creating new
        schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a ``status:
        marked_for_deletion`` attribute.

        Args:
            id_: Id of the Schema
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/customObjects/schemas/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("showFields", show_fields)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CustomObjectsSchemasResponseWithSchema],
            error_mapper=retrieve_a_schema_error_mapper,
            request_options=request_options,
        )

    def update_a_schema(
        self,
        schema_id: str,
        *,
        show_fields: str | None = "all",
        validate_only: bool | None = False,
        body: CustomObjectsSchemasRequestUpdateASchema | CustomObjectsSchemasRequestUpdateASchemaDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsSchemasResponseUpdateASchema, UpdateASchemaErrorBody]:
        """Make an update to a given schema.

        To delete a schema field, reference the field delete endpoint:
        https://developers.activecampaign.com/reference/delete-a-field-1

        Users are encouraged to leverage the ``?showFields=all`` query parameter when programmatically creating new
        schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a ``status:
        marked_for_deletion`` attribute.

        Args:
            schema_id: Id of Schema being updated
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            validate_only: When set to ``true`` the API will validate the schema update without saving changes
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/customObjects/schemas/{schemaId}"),
            path_params=[param[str]("schemaId", schema_id)],
            query_params=[param[str | None]("showFields", show_fields)],
            headers=[param[bool | None]("validateOnly", validate_only), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CustomObjectsSchemasRequestUpdateASchema | CustomObjectsSchemasRequestUpdateASchemaDict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[CustomObjectsSchemasResponseUpdateASchema],
            error_mapper=update_a_schema_error_mapper,
            request_options=request_options,
        )


class AsyncCustomObjectsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_a_child_schema(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CustomObjectsSchemasChildResponse, CreateAChildSchemaErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: Id of the parent schema the new child schema will extend
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/customObjects/schemas/{id}/child"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CustomObjectsSchemasChildResponse],
            error_mapper=create_a_child_schema_error_mapper,
            request_options=request_options,
        )

    async def create_a_public_schema(
        self,
        *,
        body: CustomObjectsSchemasPublicRequest | CustomObjectsSchemasPublicRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsSchemasPublicResponse, CreateAPublicSchemaErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/customObjects/schemas/public"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomObjectsSchemasPublicRequest | CustomObjectsSchemasPublicRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CustomObjectsSchemasPublicResponse],
            error_mapper=create_a_public_schema_error_mapper,
            request_options=request_options,
        )

    async def create_a_schema(
        self,
        *,
        body: CustomObjectsSchemasRequest | CustomObjectsSchemasRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsSchemasResponseWithSchema, CreateASchemaErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/customObjects/schemas"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomObjectsSchemasRequest | CustomObjectsSchemasRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CustomObjectsSchemasResponseWithSchema],
            error_mapper=create_a_schema_error_mapper,
            request_options=request_options,
        )

    async def create_or_update_record(
        self,
        schema_id: str,
        *,
        body: CustomObjectsRecordsRequest | CustomObjectsRecordsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsRecordsResponseCreateOrUpdateRecord, CreateOrUpdateRecordErrorBody]:
        """Send a ``POST`` request.

        Args:
            schema_id: ID of schema
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/customObjects/records/{schemaId}"),
            path_params=[param[str]("schemaId", schema_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomObjectsRecordsRequest | CustomObjectsRecordsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CustomObjectsRecordsResponseCreateOrUpdateRecord],
            error_mapper=create_or_update_record_error_mapper,
            request_options=request_options,
        )

    async def delete_a_field_1(
        self,
        schema_id: str,
        field_id: str,
        *,
        show_fields: str | None = "all",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsSchemasFieldsResponseDeleteAField1, RawError]:
        """Deleting a schema field is an irreversible process.

        Assuming a valid ``202 Accepted`` response is received, any associated field data on associated records will
        immediately be unavailable to the user. There may be a small delay if record requests are in the midst of
        processing when the field delete request is issued.

        The deleted field id will *not* be immediately recycled for reuse. Users are encouraged to leverage the
        ``?showFields=all`` query parameter when programmatically creating new schema fields, to ensure field id
        uniqueness. Fields that have been deleted will contain a ``status: marked_for_deletion`` attribute.

        The field delete operation is only permitted for admin users. Field deletion is not permitted on public or child
        schemas (private schemas only).

        Args:
            schema_id: Schema ID of the field to be deleted
            field_id: Field ID of the field to be deleted
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/customObjects/schemas/{schemaId}/fields/{fieldId}"),
            path_params=[param[str]("schemaId", schema_id), param[str]("fieldId", field_id)],
            query_params=[param[str | None]("showFields", show_fields)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CustomObjectsSchemasFieldsResponseDeleteAField1],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_a_record(
        self, schema_id: str, record_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, DeleteARecordErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            schema_id: ID of schema
            record_id: ID of record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/customObjects/records/{schemaId}/{recordId}"),
            path_params=[param[str]("schemaId", schema_id), param[str]("recordId", record_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=delete_a_record_error_mapper,
            request_options=request_options,
        )

    async def delete_a_record_by_external_id(
        self, schema_id: str, external_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, DeleteARecordByExternalIdErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            schema_id: ID of schema
            external_id: External ID of record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/customObjects/records/{schemaId}/external/{externalId}"),
            path_params=[param[str]("schemaId", schema_id), param[str]("externalId", external_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=delete_a_record_by_external_id_error_mapper,
            request_options=request_options,
        )

    async def delete_a_schema(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, DeleteASchemaErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: Id of schema to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/customObjects/schemas/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=delete_a_schema_error_mapper,
            request_options=request_options,
        )

    async def get_a_single_record(
        self, schema_id: str, record_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CustomObjectsRecordsResponseGetASingleRecord, GetASingleRecordErrorBody]:
        """Send a ``GET`` request.

        Args:
            schema_id: ID of schema
            record_id: ID of record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/customObjects/records/{schemaId}/{recordId}"),
            path_params=[param[str]("schemaId", schema_id), param[str]("recordId", record_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CustomObjectsRecordsResponseGetASingleRecord],
            error_mapper=get_a_single_record_error_mapper,
            request_options=request_options,
        )

    async def list_all_schemas(
        self,
        *,
        limit: int | None = 20,
        offset: int | None = 0,
        orders: list[str] | None = None,
        filters: str | None = None,
        show_fields: str | None = "all",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsSchemasResponse, ListAllSchemasErrorBody]:
        """Retrieve all schemas available within an account.

        Users are encouraged to leverage the ``?showFields=all`` query parameter when programmatically creating new
        schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a ``status:
        marked_for_deletion`` attribute.

        Args:
            limit: The number of schemas to retrieve for each API call. Maximum value is 100.
            offset: Offset index of items to return
            orders: Array of sorting criteria to fetch items
            filters: Filters schemas by different criteria
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/customObjects/schemas"),
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[list[str] | None]("orders", orders),
                param[str | None]("filters", filters),
                param[str | None]("showFields", show_fields),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CustomObjectsSchemasResponse],
            error_mapper=list_all_schemas_error_mapper,
            request_options=request_options,
        )

    async def list_records_created_from_a_schema(
        self,
        schema_id: str,
        *,
        limit: int | None = 20,
        offset: int | None = 0,
        filters: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsRecordsResponse, ListRecordsCreatedFromASchemaErrorBody]:
        """Send a ``GET`` request.

        Args:
            schema_id: ID of schema
            limit: The number of records to return for each call. Maximum value is 100.
            offset: Offset index of records to return
            filters: Use ?filters[relationships.{your-contact-relationship}][eq]={contactId} to filter records to a
                specific contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/customObjects/records/{schemaId}"),
            path_params=[param[str]("schemaId", schema_id)],
            query_params=[
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[list[str] | None]("filters", filters),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CustomObjectsRecordsResponse],
            error_mapper=list_records_created_from_a_schema_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_schema(
        self, id_: str, *, show_fields: str | None = "all", request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CustomObjectsSchemasResponseWithSchema, RetrieveASchemaErrorBody]:
        """Retrieve a specific schema by id.

        Users are encouraged to leverage the ``?showFields=all`` query parameter when programmatically creating new
        schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a ``status:
        marked_for_deletion`` attribute.

        Args:
            id_: Id of the Schema
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/customObjects/schemas/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("showFields", show_fields)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CustomObjectsSchemasResponseWithSchema],
            error_mapper=retrieve_a_schema_error_mapper,
            request_options=request_options,
        )

    async def update_a_schema(
        self,
        schema_id: str,
        *,
        show_fields: str | None = "all",
        validate_only: bool | None = False,
        body: CustomObjectsSchemasRequestUpdateASchema | CustomObjectsSchemasRequestUpdateASchemaDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomObjectsSchemasResponseUpdateASchema, UpdateASchemaErrorBody]:
        """Make an update to a given schema.

        To delete a schema field, reference the field delete endpoint:
        https://developers.activecampaign.com/reference/delete-a-field-1

        Users are encouraged to leverage the ``?showFields=all`` query parameter when programmatically creating new
        schema fields, to ensure field id uniqueness. Fields that have been deleted will contain a ``status:
        marked_for_deletion`` attribute.

        Args:
            schema_id: Id of Schema being updated
            show_fields: Toggle which fields are shown in the response body of a schema (if there hidden due to e.g.
                recently being deleted). Omit this parameter entirely to hide fields by default.
            validate_only: When set to ``true`` the API will validate the schema update without saving changes
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/customObjects/schemas/{schemaId}"),
            path_params=[param[str]("schemaId", schema_id)],
            query_params=[param[str | None]("showFields", show_fields)],
            headers=[param[bool | None]("validateOnly", validate_only), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CustomObjectsSchemasRequestUpdateASchema | CustomObjectsSchemasRequestUpdateASchemaDict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[CustomObjectsSchemasResponseUpdateASchema],
            error_mapper=update_a_schema_error_mapper,
            request_options=request_options,
        )

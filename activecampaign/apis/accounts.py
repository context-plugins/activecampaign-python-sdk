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
from ..errors.bulk_delete_accounts_error import BulkDeleteAccountsErrorBody, bulk_delete_accounts_error_mapper
from ..errors.create_a_customfieldmeta_error import (
    CreateACustomfieldmetaErrorBody,
    create_a_customfieldmeta_error_mapper,
)
from ..errors.create_an_account1_error import CreateAnAccount1ErrorBody, create_an_account1_error_mapper
from ..errors.create_an_account_new_error import CreateAnAccountNewErrorBody, create_an_account_new_error_mapper
from ..errors.delete_a_custom_field_error import DeleteACustomFieldErrorBody, delete_a_custom_field_error_mapper
from ..errors.delete_a_custom_field_value_error import (
    DeleteACustomFieldValueErrorBody,
    delete_a_custom_field_value_error_mapper,
)
from ..errors.delete_an_account_error import DeleteAnAccountErrorBody, delete_an_account_error_mapper
from ..errors.delete_an_association1_error import DeleteAnAssociation1ErrorBody, delete_an_association1_error_mapper
from ..errors.list_all_accounts_error import ListAllAccountsErrorBody, list_all_accounts_error_mapper
from ..errors.retrieve_a_custom_field_meta_error import (
    RetrieveACustomFieldMetaErrorBody,
    retrieve_a_custom_field_meta_error_mapper,
)
from ..errors.retrieve_a_custom_field_value_error import (
    RetrieveACustomFieldValueErrorBody,
    retrieve_a_custom_field_value_error_mapper,
)
from ..errors.retrieve_an_association_error import RetrieveAnAssociationErrorBody, retrieve_an_association_error_mapper
from ..errors.update_a_custom_field_error import UpdateACustomFieldErrorBody, update_a_custom_field_error_mapper
from ..errors.update_a_custom_field_value_error import (
    UpdateACustomFieldValueErrorBody,
    update_a_custom_field_value_error_mapper,
)
from ..errors.update_an_account_new_error import UpdateAnAccountNewErrorBody, update_an_account_new_error_mapper
from ..models.account_contacts_request import AccountContactsRequest, AccountContactsRequestDict
from ..models.account_contacts_response import AccountContactsResponse
from ..models.account_contacts_response_list_all_associations1 import AccountContactsResponseListAllAssociations1
from ..models.account_contacts_response_retrieve_an_association import AccountContactsResponseRetrieveAnAssociation
from ..models.account_contacts_response_update_an_association1 import AccountContactsResponseUpdateAnAssociation1
from ..models.account_custom_field_data_bulk_create_request import (
    AccountCustomFieldDataBulkCreateRequest,
    AccountCustomFieldDataBulkCreateRequestDict,
)
from ..models.account_custom_field_data_bulk_create_response import AccountCustomFieldDataBulkCreateResponse
from ..models.account_custom_field_data_bulk_update_request import (
    AccountCustomFieldDataBulkUpdateRequest,
    AccountCustomFieldDataBulkUpdateRequestDict,
)
from ..models.account_custom_field_data_bulk_update_response import AccountCustomFieldDataBulkUpdateResponse
from ..models.account_custom_field_data_request import AccountCustomFieldDataRequest, AccountCustomFieldDataRequestDict
from ..models.account_custom_field_data_request_update_a_custom_field_value import (
    AccountCustomFieldDataRequestUpdateACustomFieldValue,
    AccountCustomFieldDataRequestUpdateACustomFieldValueDict,
)
from ..models.account_custom_field_data_response import AccountCustomFieldDataResponse
from ..models.account_custom_field_data_response_delete_a_custom_field_value import (
    AccountCustomFieldDataResponseDeleteACustomFieldValue,
)
from ..models.account_custom_field_data_response_list_all_custom_field_values2 import (
    AccountCustomFieldDataResponseListAllCustomFieldValues2,
)
from ..models.account_custom_field_data_response_retrieve_a_custom_field_value import (
    AccountCustomFieldDataResponseRetrieveACustomFieldValue,
)
from ..models.account_custom_field_data_response_update_a_custom_field_value import (
    AccountCustomFieldDataResponseUpdateACustomFieldValue,
)
from ..models.account_custom_field_meta_request import AccountCustomFieldMetaRequest, AccountCustomFieldMetaRequestDict
from ..models.account_custom_field_meta_request_update_a_custom_field import (
    AccountCustomFieldMetaRequestUpdateACustomField,
    AccountCustomFieldMetaRequestUpdateACustomFieldDict,
)
from ..models.account_custom_field_meta_response import AccountCustomFieldMetaResponse
from ..models.account_custom_field_meta_response_delete_a_custom_field import (
    AccountCustomFieldMetaResponseDeleteACustomField,
)
from ..models.account_custom_field_meta_response_list_all_custom_fields_meta import (
    AccountCustomFieldMetaResponseListAllCustomFieldsMeta,
)
from ..models.accounts_bulk_delete_response import AccountsBulkDeleteResponse
from ..models.accounts_notes_request import AccountsNotesRequest, AccountsNotesRequestDict
from ..models.accounts_notes_response import AccountsNotesResponse
from ..models.accounts_notes_response_update_a_account_note import AccountsNotesResponseUpdateAAccountNote
from ..models.accounts_request import AccountsRequest, AccountsRequestDict
from ..models.accounts_request_update_an_account_new import (
    AccountsRequestUpdateAnAccountNew,
    AccountsRequestUpdateAnAccountNewDict,
)
from ..models.accounts_response import AccountsResponse
from ..models.accounts_response_retrieve_an_account import AccountsResponseRetrieveAnAccount
from ..server.server import Server


class Accounts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountsWithRawResponse(client, server, auth)

    def bulk_create_a_custom_account_field_value(
        self,
        *,
        body: AccountCustomFieldDataBulkCreateRequest | AccountCustomFieldDataBulkCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldDataBulkCreateResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.bulk_create_a_custom_account_field_value(body=body, request_options=request_options)
        )

    def bulk_delete_accounts(
        self, *, ids: int | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> AccountsBulkDeleteResponse:
        """Delete an existing account

        Args:
            ids: An integer id of the account to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.bulk_delete_accounts(ids=ids, request_options=request_options))

    def bulk_update_a_custom_account_field_value(
        self,
        *,
        body: AccountCustomFieldDataBulkUpdateRequest | AccountCustomFieldDataBulkUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldDataBulkUpdateResponse:
        """Send a ``PATCH`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.bulk_update_a_custom_account_field_value(body=body, request_options=request_options)
        )

    def create_a_custom_field_value(
        self,
        *,
        body: AccountCustomFieldDataRequest | AccountCustomFieldDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldDataResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_a_custom_field_value(body=body, request_options=request_options))

    def create_a_customfieldmeta(
        self,
        *,
        body: AccountCustomFieldMetaRequest | AccountCustomFieldMetaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldMetaResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``Any | RawError``."""
        return unwrap(self._with_raw_response.create_a_customfieldmeta(body=body, request_options=request_options))

    def create_an_account_1(
        self,
        *,
        body: AccountContactsRequest | AccountContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountContactsResponse:
        """Create a new account association

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 422 ``error`` is ``AccountContacts422ErrorCreateAnAccount1 | RawError``."""
        return unwrap(self._with_raw_response.create_an_account_1(body=body, request_options=request_options))

    def create_an_account_new(
        self,
        *,
        body: AccountsRequest | AccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountsResponse:
        """Create a new account

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 422 ``error`` is ``Accounts422ErrorCreateAnAccountNew | RawError``."""
        return unwrap(self._with_raw_response.create_an_account_new(body=body, request_options=request_options))

    def create_an_account_note(
        self,
        id_: str,
        *,
        body: AccountsNotesRequest | AccountsNotesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountsNotesResponse:
        """Create a new note for an account

        Args:
            id_: Account's id to assign new note to
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_an_account_note(id_, body=body, request_options=request_options))

    def delete_a_custom_field(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> AccountCustomFieldMetaResponseDeleteACustomField:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the field to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountCustomFieldMeta404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_custom_field(id_, request_options=request_options))

    def delete_a_custom_field_value(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> AccountCustomFieldDataResponseDeleteACustomFieldValue:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountCustomFieldData404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_custom_field_value(id_, request_options=request_options))

    def delete_an_account(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete an existing account

        Args:
            id_: Account's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.delete_an_account(id_, request_options=request_options))

    def delete_an_association_1(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing account association

        Args:
            id_: Association's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountContacts404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_an_association_1(id_, request_options=request_options))

    def list_all_accounts(
        self,
        *,
        search: str | None = None,
        count_deals: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Retrieve all existing account

        Args:
            search: Search by name
            count_deals: Whether to compute the contactCount and dealCount counts for the number of contacts/deals
                associated with each account. Set it to true to include the right counts. If set to false or omitted
                from the call, then contactCount and dealCount will not be counted and be simply displayed as 0.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_accounts(
                search=search, count_deals=count_deals, request_options=request_options
            ),
        )

    def list_all_associations_1(
        self,
        *,
        filters_contact: int | None = None,
        filters_account: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountContactsResponseListAllAssociations1:
        """Retrieve all existing account association

        Args:
            filters_contact: Filter by Contact ID
            filters_account: Filter by Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_all_associations_1(
                filters_contact=filters_contact, filters_account=filters_account, request_options=request_options
            ),
        )

    def list_all_custom_field_values_2(
        self, *, filters_customer_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> AccountCustomFieldDataResponseListAllCustomFieldValues2:
        """Send a ``GET`` request.

        Args:
            filters_customer_account_id: Filter results by a specific account (note that Id uses a capital I)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_all_custom_field_values_2(
                filters_customer_account_id=filters_customer_account_id, request_options=request_options
            ),
        )

    def list_all_custom_fields_meta(
        self, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> AccountCustomFieldMetaResponseListAllCustomFieldsMeta:
        """Send a ``GET`` request.

        Args:
            limit: The number of fields returned per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_all_custom_fields_meta(limit=limit, request_options=request_options))

    def retrieve_a_custom_field_meta(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> AccountCustomFieldMetaResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the field to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountCustomFieldMeta404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_custom_field_meta(id_, request_options=request_options))

    def retrieve_a_custom_field_value(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> AccountCustomFieldDataResponseRetrieveACustomFieldValue:
        """Send a ``GET`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountCustomFieldData404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_custom_field_value(id_, request_options=request_options))

    def retrieve_an_account(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> AccountsResponseRetrieveAnAccount:
        """Retrieve an existing account

        Args:
            id_: Account's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.retrieve_an_account(id_, request_options=request_options))

    def retrieve_an_association(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> AccountContactsResponseRetrieveAnAssociation:
        """Retrieve an existing account association

        Args:
            id_: Association's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountContacts404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.retrieve_an_association(id_, request_options=request_options))

    def update_a_account_note(
        self,
        id_: str,
        noteid: str,
        *,
        body: AccountsNotesRequest | AccountsNotesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountsNotesResponseUpdateAAccountNote:
        """Update an existing note for a account

        Args:
            id_: Account's id to assign new note to
            noteid: Account note's id to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_a_account_note(id_, noteid, body=body, request_options=request_options)
        )

    def update_a_custom_field(
        self,
        id_: int,
        *,
        body: (
            AccountCustomFieldMetaRequestUpdateACustomField | AccountCustomFieldMetaRequestUpdateACustomFieldDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldMetaResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the custom field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountCustomFieldMeta404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.update_a_custom_field(id_, body=body, request_options=request_options))

    def update_a_custom_field_value(
        self,
        id_: int,
        *,
        body: (
            AccountCustomFieldDataRequestUpdateACustomFieldValue
            | AccountCustomFieldDataRequestUpdateACustomFieldValueDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldDataResponseUpdateACustomFieldValue:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the custom fields value to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountCustomFieldData404ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.update_a_custom_field_value(id_, body=body, request_options=request_options)
        )

    def update_an_account_new(
        self,
        id_: int,
        *,
        body: AccountsRequestUpdateAnAccountNew | AccountsRequestUpdateAnAccountNewDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountsResponse:
        """Update an existing account

        Args:
            id_: Account's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.update_an_account_new(id_, body=body, request_options=request_options))

    def update_an_association_1(
        self,
        id_: int,
        *,
        body: AccountContactsRequest | AccountContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountContactsResponseUpdateAnAssociation1:
        """Update an existing account association

        Args:
            id_: Association's ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_an_association_1(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AccountsWithRawResponse:
        return self._with_raw_response


class AsyncAccounts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountsWithRawResponse(client, server, auth)

    async def bulk_create_a_custom_account_field_value(
        self,
        *,
        body: AccountCustomFieldDataBulkCreateRequest | AccountCustomFieldDataBulkCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldDataBulkCreateResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.bulk_create_a_custom_account_field_value(
                body=body, request_options=request_options
            ),
        )

    async def bulk_delete_accounts(
        self, *, ids: int | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AccountsBulkDeleteResponse:
        """Delete an existing account

        Args:
            ids: An integer id of the account to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.bulk_delete_accounts(ids=ids, request_options=request_options))

    async def bulk_update_a_custom_account_field_value(
        self,
        *,
        body: AccountCustomFieldDataBulkUpdateRequest | AccountCustomFieldDataBulkUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldDataBulkUpdateResponse:
        """Send a ``PATCH`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.bulk_update_a_custom_account_field_value(
                body=body, request_options=request_options
            ),
        )

    async def create_a_custom_field_value(
        self,
        *,
        body: AccountCustomFieldDataRequest | AccountCustomFieldDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldDataResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_a_custom_field_value(body=body, request_options=request_options)
        )

    async def create_a_customfieldmeta(
        self,
        *,
        body: AccountCustomFieldMetaRequest | AccountCustomFieldMetaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldMetaResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.create_a_customfieldmeta(body=body, request_options=request_options)
        )

    async def create_an_account_1(
        self,
        *,
        body: AccountContactsRequest | AccountContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountContactsResponse:
        """Create a new account association

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 422 ``error`` is ``AccountContacts422ErrorCreateAnAccount1 | RawError``."""
        return unwrap(await self._with_raw_response.create_an_account_1(body=body, request_options=request_options))

    async def create_an_account_new(
        self,
        *,
        body: AccountsRequest | AccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountsResponse:
        """Create a new account

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 422 ``error`` is ``Accounts422ErrorCreateAnAccountNew | RawError``."""
        return unwrap(await self._with_raw_response.create_an_account_new(body=body, request_options=request_options))

    async def create_an_account_note(
        self,
        id_: str,
        *,
        body: AccountsNotesRequest | AccountsNotesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountsNotesResponse:
        """Create a new note for an account

        Args:
            id_: Account's id to assign new note to
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_an_account_note(id_, body=body, request_options=request_options)
        )

    async def delete_a_custom_field(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AccountCustomFieldMetaResponseDeleteACustomField:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the field to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountCustomFieldMeta404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_custom_field(id_, request_options=request_options))

    async def delete_a_custom_field_value(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AccountCustomFieldDataResponseDeleteACustomFieldValue:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountCustomFieldData404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_custom_field_value(id_, request_options=request_options))

    async def delete_an_account(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing account

        Args:
            id_: Account's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.delete_an_account(id_, request_options=request_options))

    async def delete_an_association_1(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing account association

        Args:
            id_: Association's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountContacts404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_an_association_1(id_, request_options=request_options))

    async def list_all_accounts(
        self,
        *,
        search: str | None = None,
        count_deals: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Retrieve all existing account

        Args:
            search: Search by name
            count_deals: Whether to compute the contactCount and dealCount counts for the number of contacts/deals
                associated with each account. Set it to true to include the right counts. If set to false or omitted
                from the call, then contactCount and dealCount will not be counted and be simply displayed as 0.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_accounts(
                search=search, count_deals=count_deals, request_options=request_options
            ),
        )

    async def list_all_associations_1(
        self,
        *,
        filters_contact: int | None = None,
        filters_account: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountContactsResponseListAllAssociations1:
        """Retrieve all existing account association

        Args:
            filters_contact: Filter by Contact ID
            filters_account: Filter by Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_associations_1(
                filters_contact=filters_contact, filters_account=filters_account, request_options=request_options
            ),
        )

    async def list_all_custom_field_values_2(
        self,
        *,
        filters_customer_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldDataResponseListAllCustomFieldValues2:
        """Send a ``GET`` request.

        Args:
            filters_customer_account_id: Filter results by a specific account (note that Id uses a capital I)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_custom_field_values_2(
                filters_customer_account_id=filters_customer_account_id, request_options=request_options
            ),
        )

    async def list_all_custom_fields_meta(
        self, *, limit: int | None = 100, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AccountCustomFieldMetaResponseListAllCustomFieldsMeta:
        """Send a ``GET`` request.

        Args:
            limit: The number of fields returned per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_custom_fields_meta(limit=limit, request_options=request_options)
        )

    async def retrieve_a_custom_field_meta(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AccountCustomFieldMetaResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the field to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountCustomFieldMeta404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_custom_field_meta(id_, request_options=request_options))

    async def retrieve_a_custom_field_value(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AccountCustomFieldDataResponseRetrieveACustomFieldValue:
        """Send a ``GET`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountCustomFieldData404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_custom_field_value(id_, request_options=request_options))

    async def retrieve_an_account(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AccountsResponseRetrieveAnAccount:
        """Retrieve an existing account

        Args:
            id_: Account's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.retrieve_an_account(id_, request_options=request_options))

    async def retrieve_an_association(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AccountContactsResponseRetrieveAnAssociation:
        """Retrieve an existing account association

        Args:
            id_: Association's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountContacts404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_an_association(id_, request_options=request_options))

    async def update_a_account_note(
        self,
        id_: str,
        noteid: str,
        *,
        body: AccountsNotesRequest | AccountsNotesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountsNotesResponseUpdateAAccountNote:
        """Update an existing note for a account

        Args:
            id_: Account's id to assign new note to
            noteid: Account note's id to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_account_note(id_, noteid, body=body, request_options=request_options)
        )

    async def update_a_custom_field(
        self,
        id_: int,
        *,
        body: (
            AccountCustomFieldMetaRequestUpdateACustomField | AccountCustomFieldMetaRequestUpdateACustomFieldDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldMetaResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the custom field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountCustomFieldMeta404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_custom_field(id_, body=body, request_options=request_options)
        )

    async def update_a_custom_field_value(
        self,
        id_: int,
        *,
        body: (
            AccountCustomFieldDataRequestUpdateACustomFieldValue
            | AccountCustomFieldDataRequestUpdateACustomFieldValueDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountCustomFieldDataResponseUpdateACustomFieldValue:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the custom fields value to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``AccountCustomFieldData404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_custom_field_value(id_, body=body, request_options=request_options)
        )

    async def update_an_account_new(
        self,
        id_: int,
        *,
        body: AccountsRequestUpdateAnAccountNew | AccountsRequestUpdateAnAccountNewDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountsResponse:
        """Update an existing account

        Args:
            id_: Account's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.update_an_account_new(id_, body=body, request_options=request_options)
        )

    async def update_an_association_1(
        self,
        id_: int,
        *,
        body: AccountContactsRequest | AccountContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountContactsResponseUpdateAnAssociation1:
        """Update an existing account association

        Args:
            id_: Association's ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_an_association_1(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAccountsWithRawResponse:
        return self._with_raw_response


class AccountsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def bulk_create_a_custom_account_field_value(
        self,
        *,
        body: AccountCustomFieldDataBulkCreateRequest | AccountCustomFieldDataBulkCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldDataBulkCreateResponse, RawError]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accountCustomFieldData/bulkCreate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AccountCustomFieldDataBulkCreateRequest | AccountCustomFieldDataBulkCreateRequestDict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountCustomFieldDataBulkCreateResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def bulk_delete_accounts(
        self, *, ids: int | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AccountsBulkDeleteResponse, BulkDeleteAccountsErrorBody]:
        """Delete an existing account

        Args:
            ids: An integer id of the account to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/accounts/bulk_delete"),
            query_params=[param[int | None]("[]ids", ids)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountsBulkDeleteResponse],
            error_mapper=bulk_delete_accounts_error_mapper,
            request_options=request_options,
        )

    def bulk_update_a_custom_account_field_value(
        self,
        *,
        body: AccountCustomFieldDataBulkUpdateRequest | AccountCustomFieldDataBulkUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldDataBulkUpdateResponse, RawError]:
        """Send a ``PATCH`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/accountCustomFieldData/bulkUpdate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AccountCustomFieldDataBulkUpdateRequest | AccountCustomFieldDataBulkUpdateRequestDict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountCustomFieldDataBulkUpdateResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_a_custom_field_value(
        self,
        *,
        body: AccountCustomFieldDataRequest | AccountCustomFieldDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldDataResponse, RawError]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accountCustomFieldData"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountCustomFieldDataRequest | AccountCustomFieldDataRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountCustomFieldDataResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_a_customfieldmeta(
        self,
        *,
        body: AccountCustomFieldMetaRequest | AccountCustomFieldMetaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldMetaResponse, CreateACustomfieldmetaErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accountCustomFieldMeta"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountCustomFieldMetaRequest | AccountCustomFieldMetaRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountCustomFieldMetaResponse],
            error_mapper=create_a_customfieldmeta_error_mapper,
            request_options=request_options,
        )

    def create_an_account_1(
        self,
        *,
        body: AccountContactsRequest | AccountContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountContactsResponse, CreateAnAccount1ErrorBody]:
        """Create a new account association

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accountContacts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountContactsRequest | AccountContactsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountContactsResponse],
            error_mapper=create_an_account1_error_mapper,
            request_options=request_options,
        )

    def create_an_account_new(
        self,
        *,
        body: AccountsRequest | AccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountsResponse, CreateAnAccountNewErrorBody]:
        """Create a new account

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountsRequest | AccountsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountsResponse],
            error_mapper=create_an_account_new_error_mapper,
            request_options=request_options,
        )

    def create_an_account_note(
        self,
        id_: str,
        *,
        body: AccountsNotesRequest | AccountsNotesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountsNotesResponse, RawError]:
        """Create a new note for an account

        Args:
            id_: Account's id to assign new note to
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accounts/{id}/notes"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountsNotesRequest | AccountsNotesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountsNotesResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_a_custom_field(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AccountCustomFieldMetaResponseDeleteACustomField, DeleteACustomFieldErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the field to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/accountCustomFieldMeta/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountCustomFieldMetaResponseDeleteACustomField],
            error_mapper=delete_a_custom_field_error_mapper,
            request_options=request_options,
        )

    def delete_a_custom_field_value(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AccountCustomFieldDataResponseDeleteACustomFieldValue, DeleteACustomFieldValueErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/accountCustomFieldData/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountCustomFieldDataResponseDeleteACustomFieldValue],
            error_mapper=delete_a_custom_field_value_error_mapper,
            request_options=request_options,
        )

    def delete_an_account(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAnAccountErrorBody]:
        """Delete an existing account

        Args:
            id_: Account's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/accounts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_an_account_error_mapper,
            request_options=request_options,
        )

    def delete_an_association_1(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAnAssociation1ErrorBody]:
        """Delete an existing account association

        Args:
            id_: Association's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/accountContacts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_an_association1_error_mapper,
            request_options=request_options,
        )

    def list_all_accounts(
        self,
        *,
        search: str | None = None,
        count_deals: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, ListAllAccountsErrorBody]:
        """Retrieve all existing account

        Args:
            search: Search by name
            count_deals: Whether to compute the contactCount and dealCount counts for the number of contacts/deals
                associated with each account. Set it to true to include the right counts. If set to false or omitted
                from the call, then contactCount and dealCount will not be counted and be simply displayed as 0.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accounts"),
            query_params=[param[str | None]("search", search), param[bool | None]("count_deals", count_deals)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=list_all_accounts_error_mapper,
            request_options=request_options,
        )

    def list_all_associations_1(
        self,
        *,
        filters_contact: int | None = None,
        filters_account: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountContactsResponseListAllAssociations1, RawError]:
        """Retrieve all existing account association

        Args:
            filters_contact: Filter by Contact ID
            filters_account: Filter by Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accountContacts"),
            query_params=[
                param[int | None]("filters[contact]", filters_contact),
                param[int | None]("filters[account]", filters_account),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountContactsResponseListAllAssociations1],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_all_custom_field_values_2(
        self, *, filters_customer_account_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AccountCustomFieldDataResponseListAllCustomFieldValues2, RawError]:
        """Send a ``GET`` request.

        Args:
            filters_customer_account_id: Filter results by a specific account (note that Id uses a capital I)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accountCustomFieldData"),
            query_params=[param[str | None]("filters[customerAccountId]", filters_customer_account_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountCustomFieldDataResponseListAllCustomFieldValues2],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_all_custom_fields_meta(
        self, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AccountCustomFieldMetaResponseListAllCustomFieldsMeta, RawError]:
        """Send a ``GET`` request.

        Args:
            limit: The number of fields returned per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accountCustomFieldMeta"),
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountCustomFieldMetaResponseListAllCustomFieldsMeta],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def retrieve_a_custom_field_meta(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AccountCustomFieldMetaResponse, RetrieveACustomFieldMetaErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the field to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accountCustomFieldMeta/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountCustomFieldMetaResponse],
            error_mapper=retrieve_a_custom_field_meta_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_custom_field_value(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AccountCustomFieldDataResponseRetrieveACustomFieldValue, RetrieveACustomFieldValueErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accountCustomFieldData/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountCustomFieldDataResponseRetrieveACustomFieldValue],
            error_mapper=retrieve_a_custom_field_value_error_mapper,
            request_options=request_options,
        )

    def retrieve_an_account(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AccountsResponseRetrieveAnAccount, RawError]:
        """Retrieve an existing account

        Args:
            id_: Account's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accounts/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountsResponseRetrieveAnAccount],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def retrieve_an_association(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AccountContactsResponseRetrieveAnAssociation, RetrieveAnAssociationErrorBody]:
        """Retrieve an existing account association

        Args:
            id_: Association's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accountContacts/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountContactsResponseRetrieveAnAssociation],
            error_mapper=retrieve_an_association_error_mapper,
            request_options=request_options,
        )

    def update_a_account_note(
        self,
        id_: str,
        noteid: str,
        *,
        body: AccountsNotesRequest | AccountsNotesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountsNotesResponseUpdateAAccountNote, RawError]:
        """Update an existing note for a account

        Args:
            id_: Account's id to assign new note to
            noteid: Account note's id to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/accounts/{id}/notes/{noteid}"),
            path_params=[param[str]("id", id_), param[str]("noteid", noteid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountsNotesRequest | AccountsNotesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountsNotesResponseUpdateAAccountNote],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_a_custom_field(
        self,
        id_: int,
        *,
        body: (
            AccountCustomFieldMetaRequestUpdateACustomField | AccountCustomFieldMetaRequestUpdateACustomFieldDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldMetaResponse, UpdateACustomFieldErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the custom field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/accountCustomFieldMeta/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AccountCustomFieldMetaRequestUpdateACustomField
                    | AccountCustomFieldMetaRequestUpdateACustomFieldDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountCustomFieldMetaResponse],
            error_mapper=update_a_custom_field_error_mapper,
            request_options=request_options,
        )

    def update_a_custom_field_value(
        self,
        id_: int,
        *,
        body: (
            AccountCustomFieldDataRequestUpdateACustomFieldValue
            | AccountCustomFieldDataRequestUpdateACustomFieldValueDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldDataResponseUpdateACustomFieldValue, UpdateACustomFieldValueErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the custom fields value to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/accountCustomFieldData/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AccountCustomFieldDataRequestUpdateACustomFieldValue
                    | AccountCustomFieldDataRequestUpdateACustomFieldValueDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountCustomFieldDataResponseUpdateACustomFieldValue],
            error_mapper=update_a_custom_field_value_error_mapper,
            request_options=request_options,
        )

    def update_an_account_new(
        self,
        id_: int,
        *,
        body: AccountsRequestUpdateAnAccountNew | AccountsRequestUpdateAnAccountNewDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountsResponse, UpdateAnAccountNewErrorBody]:
        """Update an existing account

        Args:
            id_: Account's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/accounts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountsRequestUpdateAnAccountNew | AccountsRequestUpdateAnAccountNewDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountsResponse],
            error_mapper=update_an_account_new_error_mapper,
            request_options=request_options,
        )

    def update_an_association_1(
        self,
        id_: int,
        *,
        body: AccountContactsRequest | AccountContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountContactsResponseUpdateAnAssociation1, RawError]:
        """Update an existing account association

        Args:
            id_: Association's ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/accountContacts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountContactsRequest | AccountContactsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[AccountContactsResponseUpdateAnAssociation1],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncAccountsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def bulk_create_a_custom_account_field_value(
        self,
        *,
        body: AccountCustomFieldDataBulkCreateRequest | AccountCustomFieldDataBulkCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldDataBulkCreateResponse, RawError]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accountCustomFieldData/bulkCreate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AccountCustomFieldDataBulkCreateRequest | AccountCustomFieldDataBulkCreateRequestDict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountCustomFieldDataBulkCreateResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def bulk_delete_accounts(
        self, *, ids: int | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AccountsBulkDeleteResponse, BulkDeleteAccountsErrorBody]:
        """Delete an existing account

        Args:
            ids: An integer id of the account to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/accounts/bulk_delete"),
            query_params=[param[int | None]("[]ids", ids)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountsBulkDeleteResponse],
            error_mapper=bulk_delete_accounts_error_mapper,
            request_options=request_options,
        )

    async def bulk_update_a_custom_account_field_value(
        self,
        *,
        body: AccountCustomFieldDataBulkUpdateRequest | AccountCustomFieldDataBulkUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldDataBulkUpdateResponse, RawError]:
        """Send a ``PATCH`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/accountCustomFieldData/bulkUpdate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AccountCustomFieldDataBulkUpdateRequest | AccountCustomFieldDataBulkUpdateRequestDict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountCustomFieldDataBulkUpdateResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_a_custom_field_value(
        self,
        *,
        body: AccountCustomFieldDataRequest | AccountCustomFieldDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldDataResponse, RawError]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accountCustomFieldData"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountCustomFieldDataRequest | AccountCustomFieldDataRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountCustomFieldDataResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_a_customfieldmeta(
        self,
        *,
        body: AccountCustomFieldMetaRequest | AccountCustomFieldMetaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldMetaResponse, CreateACustomfieldmetaErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accountCustomFieldMeta"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountCustomFieldMetaRequest | AccountCustomFieldMetaRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountCustomFieldMetaResponse],
            error_mapper=create_a_customfieldmeta_error_mapper,
            request_options=request_options,
        )

    async def create_an_account_1(
        self,
        *,
        body: AccountContactsRequest | AccountContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountContactsResponse, CreateAnAccount1ErrorBody]:
        """Create a new account association

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accountContacts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountContactsRequest | AccountContactsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountContactsResponse],
            error_mapper=create_an_account1_error_mapper,
            request_options=request_options,
        )

    async def create_an_account_new(
        self,
        *,
        body: AccountsRequest | AccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountsResponse, CreateAnAccountNewErrorBody]:
        """Create a new account

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountsRequest | AccountsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountsResponse],
            error_mapper=create_an_account_new_error_mapper,
            request_options=request_options,
        )

    async def create_an_account_note(
        self,
        id_: str,
        *,
        body: AccountsNotesRequest | AccountsNotesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountsNotesResponse, RawError]:
        """Create a new note for an account

        Args:
            id_: Account's id to assign new note to
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accounts/{id}/notes"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountsNotesRequest | AccountsNotesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountsNotesResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_a_custom_field(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AccountCustomFieldMetaResponseDeleteACustomField, DeleteACustomFieldErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the field to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/accountCustomFieldMeta/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountCustomFieldMetaResponseDeleteACustomField],
            error_mapper=delete_a_custom_field_error_mapper,
            request_options=request_options,
        )

    async def delete_a_custom_field_value(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AccountCustomFieldDataResponseDeleteACustomFieldValue, DeleteACustomFieldValueErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/accountCustomFieldData/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountCustomFieldDataResponseDeleteACustomFieldValue],
            error_mapper=delete_a_custom_field_value_error_mapper,
            request_options=request_options,
        )

    async def delete_an_account(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAnAccountErrorBody]:
        """Delete an existing account

        Args:
            id_: Account's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/accounts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_an_account_error_mapper,
            request_options=request_options,
        )

    async def delete_an_association_1(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAnAssociation1ErrorBody]:
        """Delete an existing account association

        Args:
            id_: Association's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/accountContacts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_an_association1_error_mapper,
            request_options=request_options,
        )

    async def list_all_accounts(
        self,
        *,
        search: str | None = None,
        count_deals: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, ListAllAccountsErrorBody]:
        """Retrieve all existing account

        Args:
            search: Search by name
            count_deals: Whether to compute the contactCount and dealCount counts for the number of contacts/deals
                associated with each account. Set it to true to include the right counts. If set to false or omitted
                from the call, then contactCount and dealCount will not be counted and be simply displayed as 0.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accounts"),
            query_params=[param[str | None]("search", search), param[bool | None]("count_deals", count_deals)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=list_all_accounts_error_mapper,
            request_options=request_options,
        )

    async def list_all_associations_1(
        self,
        *,
        filters_contact: int | None = None,
        filters_account: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountContactsResponseListAllAssociations1, RawError]:
        """Retrieve all existing account association

        Args:
            filters_contact: Filter by Contact ID
            filters_account: Filter by Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accountContacts"),
            query_params=[
                param[int | None]("filters[contact]", filters_contact),
                param[int | None]("filters[account]", filters_account),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountContactsResponseListAllAssociations1],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_all_custom_field_values_2(
        self,
        *,
        filters_customer_account_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldDataResponseListAllCustomFieldValues2, RawError]:
        """Send a ``GET`` request.

        Args:
            filters_customer_account_id: Filter results by a specific account (note that Id uses a capital I)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accountCustomFieldData"),
            query_params=[param[str | None]("filters[customerAccountId]", filters_customer_account_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountCustomFieldDataResponseListAllCustomFieldValues2],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_all_custom_fields_meta(
        self, *, limit: int | None = 100, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AccountCustomFieldMetaResponseListAllCustomFieldsMeta, RawError]:
        """Send a ``GET`` request.

        Args:
            limit: The number of fields returned per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accountCustomFieldMeta"),
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountCustomFieldMetaResponseListAllCustomFieldsMeta],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def retrieve_a_custom_field_meta(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AccountCustomFieldMetaResponse, RetrieveACustomFieldMetaErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the field to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accountCustomFieldMeta/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountCustomFieldMetaResponse],
            error_mapper=retrieve_a_custom_field_meta_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_custom_field_value(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AccountCustomFieldDataResponseRetrieveACustomFieldValue, RetrieveACustomFieldValueErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accountCustomFieldData/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountCustomFieldDataResponseRetrieveACustomFieldValue],
            error_mapper=retrieve_a_custom_field_value_error_mapper,
            request_options=request_options,
        )

    async def retrieve_an_account(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AccountsResponseRetrieveAnAccount, RawError]:
        """Retrieve an existing account

        Args:
            id_: Account's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accounts/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountsResponseRetrieveAnAccount],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def retrieve_an_association(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AccountContactsResponseRetrieveAnAssociation, RetrieveAnAssociationErrorBody]:
        """Retrieve an existing account association

        Args:
            id_: Association's ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/accountContacts/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountContactsResponseRetrieveAnAssociation],
            error_mapper=retrieve_an_association_error_mapper,
            request_options=request_options,
        )

    async def update_a_account_note(
        self,
        id_: str,
        noteid: str,
        *,
        body: AccountsNotesRequest | AccountsNotesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountsNotesResponseUpdateAAccountNote, RawError]:
        """Update an existing note for a account

        Args:
            id_: Account's id to assign new note to
            noteid: Account note's id to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/accounts/{id}/notes/{noteid}"),
            path_params=[param[str]("id", id_), param[str]("noteid", noteid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountsNotesRequest | AccountsNotesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountsNotesResponseUpdateAAccountNote],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_a_custom_field(
        self,
        id_: int,
        *,
        body: (
            AccountCustomFieldMetaRequestUpdateACustomField | AccountCustomFieldMetaRequestUpdateACustomFieldDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldMetaResponse, UpdateACustomFieldErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the custom field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/accountCustomFieldMeta/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AccountCustomFieldMetaRequestUpdateACustomField
                    | AccountCustomFieldMetaRequestUpdateACustomFieldDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountCustomFieldMetaResponse],
            error_mapper=update_a_custom_field_error_mapper,
            request_options=request_options,
        )

    async def update_a_custom_field_value(
        self,
        id_: int,
        *,
        body: (
            AccountCustomFieldDataRequestUpdateACustomFieldValue
            | AccountCustomFieldDataRequestUpdateACustomFieldValueDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountCustomFieldDataResponseUpdateACustomFieldValue, UpdateACustomFieldValueErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the custom fields value to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/accountCustomFieldData/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AccountCustomFieldDataRequestUpdateACustomFieldValue
                    | AccountCustomFieldDataRequestUpdateACustomFieldValueDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountCustomFieldDataResponseUpdateACustomFieldValue],
            error_mapper=update_a_custom_field_value_error_mapper,
            request_options=request_options,
        )

    async def update_an_account_new(
        self,
        id_: int,
        *,
        body: AccountsRequestUpdateAnAccountNew | AccountsRequestUpdateAnAccountNewDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountsResponse, UpdateAnAccountNewErrorBody]:
        """Update an existing account

        Args:
            id_: Account's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/accounts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountsRequestUpdateAnAccountNew | AccountsRequestUpdateAnAccountNewDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountsResponse],
            error_mapper=update_an_account_new_error_mapper,
            request_options=request_options,
        )

    async def update_an_association_1(
        self,
        id_: int,
        *,
        body: AccountContactsRequest | AccountContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountContactsResponseUpdateAnAssociation1, RawError]:
        """Update an existing account association

        Args:
            id_: Association's ID
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/accountContacts/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountContactsRequest | AccountContactsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[AccountContactsResponseUpdateAnAssociation1],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.bulk_update_deal_owners_error import BulkUpdateDealOwnersErrorBody, bulk_update_deal_owners_error_mapper
from ..errors.create_a_deal_new_error import CreateADealNewErrorBody, create_a_deal_new_error_mapper
from ..errors.create_a_deal_role_error import CreateADealRoleErrorBody, create_a_deal_role_error_mapper
from ..errors.create_a_deal_stage_error import CreateADealStageErrorBody, create_a_deal_stage_error_mapper
from ..errors.create_a_deal_task_type_error import CreateADealTaskTypeErrorBody, create_a_deal_task_type_error_mapper
from ..errors.create_a_pipeline_error import CreateAPipelineErrorBody, create_a_pipeline_error_mapper
from ..errors.create_custom_deal_field_meta_error import (
    CreateCustomDealFieldMetaErrorBody,
    create_custom_deal_field_meta_error_mapper,
)
from ..errors.create_custom_deal_field_value_error import (
    CreateCustomDealFieldValueErrorBody,
    create_custom_deal_field_value_error_mapper,
)
from ..errors.create_task_error import CreateTaskErrorBody, create_task_error_mapper
from ..errors.delete_a_custom_deal_field_data_error import (
    DeleteACustomDealFieldDataErrorBody,
    delete_a_custom_deal_field_data_error_mapper,
)
from ..errors.delete_a_custom_deal_field_meta_error import (
    DeleteACustomDealFieldMetaErrorBody,
    delete_a_custom_deal_field_meta_error_mapper,
)
from ..errors.delete_a_deal_error import DeleteADealErrorBody, delete_a_deal_error_mapper
from ..errors.delete_a_deal_role_error import DeleteADealRoleErrorBody, delete_a_deal_role_error_mapper
from ..errors.delete_a_deal_task_type_error import DeleteADealTaskTypeErrorBody, delete_a_deal_task_type_error_mapper
from ..errors.delete_task_error import DeleteTaskErrorBody, delete_task_error_mapper
from ..errors.get_task_error import GetTaskErrorBody, get_task_error_mapper
from ..errors.list_all_deal_activities_error import (
    ListAllDealActivitiesErrorBody,
    list_all_deal_activities_error_mapper,
)
from ..errors.list_all_deal_roles_error import ListAllDealRolesErrorBody, list_all_deal_roles_error_mapper
from ..errors.list_all_deal_stages_error import ListAllDealStagesErrorBody, list_all_deal_stages_error_mapper
from ..errors.list_all_deal_task_types_error import ListAllDealTaskTypesErrorBody, list_all_deal_task_types_error_mapper
from ..errors.list_all_deals_error import ListAllDealsErrorBody, list_all_deals_error_mapper
from ..errors.list_all_pipelines_error import ListAllPipelinesErrorBody, list_all_pipelines_error_mapper
from ..errors.list_all_tasks_error import ListAllTasksErrorBody, list_all_tasks_error_mapper
from ..errors.move_deal_tasks_to_another_deal_task_type_error import (
    MoveDealTasksToAnotherDealTaskTypeErrorBody,
    move_deal_tasks_to_another_deal_task_type_error_mapper,
)
from ..errors.move_deals_to_another_deal_stage_error import (
    MoveDealsToAnotherDealStageErrorBody,
    move_deals_to_another_deal_stage_error_mapper,
)
from ..errors.retrieve_a_custom_deal_field_meta_error import (
    RetrieveACustomDealFieldMetaErrorBody,
    retrieve_a_custom_deal_field_meta_error_mapper,
)
from ..errors.retrieve_a_custom_deal_field_value_error import (
    RetrieveACustomDealFieldValueErrorBody,
    retrieve_a_custom_deal_field_value_error_mapper,
)
from ..errors.retrieve_a_deal_stage_error import RetrieveADealStageErrorBody, retrieve_a_deal_stage_error_mapper
from ..errors.retrieve_a_deal_task_type_error import (
    RetrieveADealTaskTypeErrorBody,
    retrieve_a_deal_task_type_error_mapper,
)
from ..errors.retrieve_a_pipeline_error import RetrieveAPipelineErrorBody, retrieve_a_pipeline_error_mapper
from ..errors.retrieve_inaccessible_pipelines_by_user_error import (
    RetrieveInaccessiblePipelinesByUserErrorBody,
    retrieve_inaccessible_pipelines_by_user_error_mapper,
)
from ..errors.update_a_custom_deal_field_meta_error import (
    UpdateACustomDealFieldMetaErrorBody,
    update_a_custom_deal_field_meta_error_mapper,
)
from ..errors.update_a_custom_deal_field_value_error import (
    UpdateACustomDealFieldValueErrorBody,
    update_a_custom_deal_field_value_error_mapper,
)
from ..errors.update_a_deal_new_error import UpdateADealNewErrorBody, update_a_deal_new_error_mapper
from ..errors.update_a_deal_stage_error import UpdateADealStageErrorBody, update_a_deal_stage_error_mapper
from ..errors.update_a_deal_task_type_error import UpdateADealTaskTypeErrorBody, update_a_deal_task_type_error_mapper
from ..errors.update_a_pipeline_error import UpdateAPipelineErrorBody, update_a_pipeline_error_mapper
from ..errors.update_task_error import UpdateTaskErrorBody, update_task_error_mapper
from ..models.deal_custom_field_data_bulk_create_request import (
    DealCustomFieldDataBulkCreateRequest,
    DealCustomFieldDataBulkCreateRequestDict,
)
from ..models.deal_custom_field_data_bulk_create_response import DealCustomFieldDataBulkCreateResponse
from ..models.deal_custom_field_data_bulk_update_request import (
    DealCustomFieldDataBulkUpdateRequest,
    DealCustomFieldDataBulkUpdateRequestDict,
)
from ..models.deal_custom_field_data_bulk_update_response import DealCustomFieldDataBulkUpdateResponse
from ..models.deal_custom_field_data_request import DealCustomFieldDataRequest, DealCustomFieldDataRequestDict
from ..models.deal_custom_field_data_request_update_a_custom_deal_field_value import (
    DealCustomFieldDataRequestUpdateACustomDealFieldValue,
    DealCustomFieldDataRequestUpdateACustomDealFieldValueDict,
)
from ..models.deal_custom_field_data_response import DealCustomFieldDataResponse
from ..models.deal_custom_field_data_response_delete_a_custom_deal_field_data import (
    DealCustomFieldDataResponseDeleteACustomDealFieldData,
)
from ..models.deal_custom_field_data_response_list_all_custom_fielddata_field_values import (
    DealCustomFieldDataResponseListAllCustomFielddataFieldValues,
)
from ..models.deal_custom_field_meta_request import DealCustomFieldMetaRequest, DealCustomFieldMetaRequestDict
from ..models.deal_custom_field_meta_request_update_a_custom_deal_field_meta import (
    DealCustomFieldMetaRequestUpdateACustomDealFieldMeta,
    DealCustomFieldMetaRequestUpdateACustomDealFieldMetaDict,
)
from ..models.deal_custom_field_meta_response import DealCustomFieldMetaResponse
from ..models.deal_custom_field_meta_response_delete_a_custom_deal_field_meta import (
    DealCustomFieldMetaResponseDeleteACustomDealFieldMeta,
)
from ..models.deal_custom_field_meta_response_retrieve_all_custom_deal_field_meta import (
    DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta,
)
from ..models.deal_group_get_inaccessible_deal_groups_response import DealGroupGetInaccessibleDealGroupsResponse
from ..models.deal_groups_request import DealGroupsRequest, DealGroupsRequestDict
from ..models.deal_groups_request_update_a_pipeline import (
    DealGroupsRequestUpdateAPipeline,
    DealGroupsRequestUpdateAPipelineDict,
)
from ..models.deal_groups_response import DealGroupsResponse
from ..models.deal_groups_response_list_all_pipelines import DealGroupsResponseListAllPipelines
from ..models.deal_groups_response_retrieve_a_pipeline import DealGroupsResponseRetrieveAPipeline
from ..models.deal_groups_response_update_a_pipeline import DealGroupsResponseUpdateAPipeline
from ..models.deal_roles_request import DealRolesRequest, DealRolesRequestDict
from ..models.deal_roles_response import DealRolesResponse
from ..models.deal_roles_response_create_a_deal_role import DealRolesResponseCreateADealRole
from ..models.deal_stages_deals_request import DealStagesDealsRequest, DealStagesDealsRequestDict
from ..models.deal_stages_deals_response import DealStagesDealsResponse
from ..models.deal_stages_request import DealStagesRequest, DealStagesRequestDict
from ..models.deal_stages_request_update_a_deal_stage import (
    DealStagesRequestUpdateADealStage,
    DealStagesRequestUpdateADealStageDict,
)
from ..models.deal_stages_response import DealStagesResponse
from ..models.deal_stages_response_list_all_deal_stages import DealStagesResponseListAllDealStages
from ..models.deal_stages_response_retrieve_a_deal_stage import DealStagesResponseRetrieveADealStage
from ..models.deal_tasks_request import DealTasksRequest, DealTasksRequestDict
from ..models.deal_tasks_request_update_task import DealTasksRequestUpdateTask, DealTasksRequestUpdateTaskDict
from ..models.deal_tasks_response import DealTasksResponse
from ..models.deal_tasks_response_get_task import DealTasksResponseGetTask
from ..models.deal_tasktypes_deal_tasks_request import DealTasktypesDealTasksRequest, DealTasktypesDealTasksRequestDict
from ..models.deal_tasktypes_deal_tasks_response import DealTasktypesDealTasksResponse
from ..models.deal_tasktypes_request import DealTasktypesRequest, DealTasktypesRequestDict
from ..models.deal_tasktypes_request_update_a_deal_task_type import (
    DealTasktypesRequestUpdateADealTaskType,
    DealTasktypesRequestUpdateADealTaskTypeDict,
)
from ..models.deal_tasktypes_response import DealTasktypesResponse
from ..models.deal_tasktypes_response_list_all_deal_task_types import DealTasktypesResponseListAllDealTaskTypes
from ..models.deals_bulk_update_request import DealsBulkUpdateRequest, DealsBulkUpdateRequestDict
from ..models.deals_bulk_update_response import DealsBulkUpdateResponse
from ..models.deals_notes_request import DealsNotesRequest, DealsNotesRequestDict
from ..models.deals_notes_request_update_a_deal_note import (
    DealsNotesRequestUpdateADealNote,
    DealsNotesRequestUpdateADealNoteDict,
)
from ..models.deals_notes_response import DealsNotesResponse
from ..models.deals_notes_response_update_a_deal_note import DealsNotesResponseUpdateADealNote
from ..models.deals_request import DealsRequest, DealsRequestDict
from ..models.deals_request_update_a_deal_new import DealsRequestUpdateADealNew, DealsRequestUpdateADealNewDict
from ..models.deals_response import DealsResponse
from ..models.deals_response_retrieve_a_deal import DealsResponseRetrieveADeal
from ..server.server import Server


class Deals:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DealsWithRawResponse(client, server, auth)

    def bulk_create_a_custom_deal_field_value(
        self,
        *,
        body: DealCustomFieldDataBulkCreateRequest | DealCustomFieldDataBulkCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealCustomFieldDataBulkCreateResponse:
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
            self._with_raw_response.bulk_create_a_custom_deal_field_value(body=body, request_options=request_options)
        )

    def bulk_update_a_custom_field_value(
        self,
        *,
        body: DealCustomFieldDataBulkUpdateRequest | DealCustomFieldDataBulkUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealCustomFieldDataBulkUpdateResponse:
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
            self._with_raw_response.bulk_update_a_custom_field_value(body=body, request_options=request_options)
        )

    def bulk_update_deal_owners(
        self,
        *,
        body: DealsBulkUpdateRequest | DealsBulkUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealsBulkUpdateResponse:
        """Update an existing deal

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``DealsBulkUpdate422ErrorBulkUpdateDealOwners | RawError``."""
        return unwrap(self._with_raw_response.bulk_update_deal_owners(body=body, request_options=request_options))

    def create_a_deal_new(
        self,
        *,
        body: DealsRequest | DealsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Create a new deal

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.create_a_deal_new(body=body, request_options=request_options))

    def create_a_deal_note(
        self,
        id_: str,
        *,
        body: DealsNotesRequest | DealsNotesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealsNotesResponse:
        """Create a new note for a deal

        Args:
            id_: The Deal's id to assign new note to
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_a_deal_note(id_, body=body, request_options=request_options))

    def create_a_deal_role(
        self,
        *,
        body: DealRolesRequest | DealRolesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealRolesResponseCreateADealRole:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.create_a_deal_role(body=body, request_options=request_options))

    def create_a_deal_stage(
        self,
        *,
        reorder: int | None = None,
        body: DealStagesRequest | DealStagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealStagesResponse:
        """Create a new stage for a pipeline

        Args:
            reorder: Whether to reorder stages within the pipeline after creating a new deal stage. Can be one of ``0``
                and ``1``. If set to ``1``, new order values will be assigned to all stages within the same pipeline. If
                deal stages with the same order exists, the stage with the highest ``id`` will be assigned with the
                lowest ``order``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.create_a_deal_stage(reorder=reorder, body=body, request_options=request_options)
        )

    def create_a_deal_task_type(
        self,
        *,
        body: DealTasktypesRequest | DealTasktypesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealTasktypesResponse:
        """Create a new task type

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.create_a_deal_task_type(body=body, request_options=request_options))

    def create_a_pipeline(
        self,
        *,
        body: DealGroupsRequest | DealGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealGroupsResponse:
        """Create a new pipeline

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.create_a_pipeline(body=body, request_options=request_options))

    def create_custom_deal_field_meta(
        self,
        *,
        body: DealCustomFieldMetaRequest | DealCustomFieldMetaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealCustomFieldMetaResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``Any | RawError``."""
        return unwrap(self._with_raw_response.create_custom_deal_field_meta(body=body, request_options=request_options))

    def create_custom_deal_field_value(
        self,
        *,
        body: DealCustomFieldDataRequest | DealCustomFieldDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealCustomFieldDataResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``DealCustomFieldDataResponseCreateCustomDealFieldValueOneOf | RawError``."""
        return unwrap(
            self._with_raw_response.create_custom_deal_field_value(body=body, request_options=request_options)
        )

    def create_task(
        self,
        *,
        body: DealTasksRequest | DealTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Create a new task

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.create_task(body=body, request_options=request_options))

    def delete_a_custom_deal_field_data(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> DealCustomFieldDataResponseDeleteACustomDealFieldData:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``DealCustomFieldData404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_custom_deal_field_data(id_, request_options=request_options))

    def delete_a_custom_deal_field_meta(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> DealCustomFieldMetaResponseDeleteACustomDealFieldMeta:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the field to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``DealCustomFieldMeta404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_custom_deal_field_meta(id_, request_options=request_options))

    def delete_a_deal(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Delete an existing deal

        Args:
            id_: The Deal's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.delete_a_deal(id_, request_options=request_options))

    def delete_a_deal_role(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: Deal role's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.delete_a_deal_role(id_, request_options=request_options))

    def delete_a_deal_stage(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete an existing stage

        Args:
            id_: Deal stage's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_a_deal_stage(id_, request_options=request_options))

    def delete_a_deal_task_type(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete an existing task type

        Args:
            id_: Deal task type's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: 403 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.delete_a_deal_task_type(id_, request_options=request_options))

    def delete_a_pipeline(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> Any:
        """Delete an existing pipeline

        Args:
            id_: Pipeline's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_a_pipeline(id_, request_options=request_options))

    def delete_task(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete an existing task

        Args:
            id_: The task id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.delete_task(id_, request_options=request_options))

    def get_task(self, id_: int, *, request_options: RequestOptionsOrDict | None = None) -> DealTasksResponseGetTask:
        """Retrieve an existing task

        Args:
            id_: The ID of the task
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_task(id_, request_options=request_options))

    def list_all_custom_fielddata_field_values(
        self, *, filters_deal_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DealCustomFieldDataResponseListAllCustomFielddataFieldValues:
        """Send a ``GET`` request.

        Args:
            filters_deal_id: Filter results by a specific deal (note that Id uses a capital I)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_all_custom_fielddata_field_values(
                filters_deal_id=filters_deal_id, request_options=request_options
            ),
        )

    def list_all_deal_activities(
        self,
        *,
        exclude: str | None = None,
        deal: str | None = None,
        filters_data_type: str | None = None,
        filters_data_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """View a recent activity for Deals. A specific deal's activity can also be viewed using
        /api/3/deals/[dealID]/dealActivities.

        Args:
            exclude: Include this param to exclude "email", "connection_email", and "LinkData" activity types
            deal: Filter by deal ID
            filters_data_type: Enter any dataType (see Response Details) to filter by that type. Examples: "userid" or
                task" or "note"
            filters_data_id: Enter any dataId (see Response details) to filter by related object. Example "291" for a
                note with ID 291
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_deal_activities(
                exclude=exclude,
                deal=deal,
                filters_data_type=filters_data_type,
                filters_data_id=filters_data_id,
                request_options=request_options,
            ),
        )

    def list_all_deal_roles(
        self, *, search: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DealRolesResponse:
        """Send a ``GET`` request.

        Args:
            search: (optional string used to search for matching titles)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.list_all_deal_roles(search=search, request_options=request_options))

    def list_all_deal_stages(
        self,
        *,
        filters_title: str | None = None,
        filters_d_groupid: str | None = None,
        orders_title: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealStagesResponseListAllDealStages:
        """Retrieve all existing stages

        Args:
            filters_title: Filter by deal stages' titles. Any stages whose titles partial-match the filter value are
                returned
            filters_d_groupid: Filter by pipeline's id
            orders_title: Order by deal stage's title
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_deal_stages(
                filters_title=filters_title,
                filters_d_groupid=filters_d_groupid,
                orders_title=orders_title,
                request_options=request_options,
            ),
        )

    def list_all_deal_task_types(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> DealTasktypesResponseListAllDealTaskTypes:
        """Retrieve all existing task types

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.list_all_deal_task_types(request_options=request_options))

    def list_all_deals(
        self,
        *,
        filters_search: str | None = None,
        filters_search_field: str | None = None,
        filters_title: str | None = None,
        filters_stage: int | None = None,
        filters_group: int | None = None,
        filters_status: int | None = None,
        filters_owner: int | None = None,
        filters_nextdate_range: str | None = None,
        filters_tag: str | None = None,
        filters_tasktype: str | None = None,
        filters_created_before: Date | None = None,
        filters_created_after: Date | None = None,
        filters_updated_before: Date | None = None,
        filters_updated_after: Date | None = None,
        filters_organization: int | None = None,
        filters_minimum_value: int | None = None,
        filters_maximum_value: int | None = None,
        filters_score_greater_than: str | None = None,
        filters_score_less_than: str | None = None,
        filters_score: str | None = None,
        orders_title: str | None = "ASC",
        orders_value: str | None = "ASC",
        orders_cdate: str | None = "ASC",
        orders_contact_name: str | None = "ASC",
        orders_contact_orgname: str | None = "ASC",
        orders_next_action: str | None = "ASC",
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealsResponse:
        """Retrieve all existing deals

        Args:
            filters_search: Search text to use with ``search_field`` parameter.
            filters_search_field: Field to search for. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__.
            filters_title: Filter by deal's title
            filters_stage: Filter by deal's stage
            filters_group: Filter by deal's pipeline
            filters_status: Filter by deal's status. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__
            filters_owner: Filter by deal's owner
            filters_nextdate_range: Filter by deal's tasks due dates. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__
            filters_tag: Filter by tag names associated with deal's primary contact. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__.
            filters_tasktype: Filter by deals that have tasks with given type
            filters_created_before: Returns deals that are created less than given date
            filters_created_after: Returns deals that are created greater than or equal to given date
            filters_updated_before: Returns deals that are updated less than given date
            filters_updated_after: Returns deals that are updated greater than or equal to given date
            filters_organization: Filter by deal's primary contact's organization's id
            filters_minimum_value: In USD with dollar portion. Returns deals whose values are greater than or equal to
                given value
            filters_maximum_value: In USD with dollar portion. Returns deals whose values are less than or equal to
                given value
            filters_score_greater_than: In a format of ``<score_id>:<score_value>``. Returns deals whose score value is
                greater than given value
            filters_score_less_than: In a format of ``<score_id>:<score_value>``. Returns deals whose score value is
                less than given value
            filters_score: In a format of ``<score_id>:<score_value>``. Returns deals whose score value is equal to
                given value
            orders_title: Order by deal's title.
            orders_value: Order by deal's value.
            orders_cdate: Order by deal's created date.
            orders_contact_name: Order by deal's primary contact's first name.
            orders_contact_orgname: Order by deal's primary contact's organization name.
            orders_next_action: Order by deal's next task's due date first. Then append deals with no next task. Lastly
                append deals with overdue tasks. If dates are the same, order by deal's id.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_deals(
                filters_search=filters_search,
                filters_search_field=filters_search_field,
                filters_title=filters_title,
                filters_stage=filters_stage,
                filters_group=filters_group,
                filters_status=filters_status,
                filters_owner=filters_owner,
                filters_nextdate_range=filters_nextdate_range,
                filters_tag=filters_tag,
                filters_tasktype=filters_tasktype,
                filters_created_before=filters_created_before,
                filters_created_after=filters_created_after,
                filters_updated_before=filters_updated_before,
                filters_updated_after=filters_updated_after,
                filters_organization=filters_organization,
                filters_minimum_value=filters_minimum_value,
                filters_maximum_value=filters_maximum_value,
                filters_score_greater_than=filters_score_greater_than,
                filters_score_less_than=filters_score_less_than,
                filters_score=filters_score,
                orders_title=orders_title,
                orders_value=orders_value,
                orders_cdate=orders_cdate,
                orders_contact_name=orders_contact_name,
                orders_contact_orgname=orders_contact_orgname,
                orders_next_action=orders_next_action,
                request_options=request_options,
            ),
        )

    def list_all_pipelines(
        self,
        *,
        filters_title: str | None = None,
        filters_have_stages: int | None = None,
        orders_title: str | None = "ASC",
        orders_popular: str | None = "ASC",
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealGroupsResponseListAllPipelines:
        """Retrieve all existing pipelines

        Args:
            filters_title: Filter by pipeline's title. The filter matches any pipeline titles that contain the provided
                title (i.e. "Contact" matches all of "In Contact", "To Contact", and "Contact Pipeline").
            filters_have_stages: Filter by whether pipelines have deal stages. Can be either ``1`` or ``0``. If ``1``,
                only pipelines with at least one stage will be returned.
            orders_title: Order by Pipeline's title
            orders_popular: Order by number of deals each pipeline has. If pipelines have same number of deals,
                pipelines' created dates are used to determine the order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_pipelines(
                filters_title=filters_title,
                filters_have_stages=filters_have_stages,
                orders_title=orders_title,
                orders_popular=orders_popular,
                request_options=request_options,
            ),
        )

    def list_all_tasks(
        self,
        *,
        filters_title: str | None = None,
        filters_reltype: str | None = None,
        filters_relid: int | None = None,
        filters_status: int | None = None,
        filters_note: str | None = None,
        filters_duedate: Date | None = None,
        filters_d_tasktypeid: int | None = None,
        filters_userid: int | None = None,
        filters_due_after: str | None = None,
        fitlers_due_before: str | None = None,
        filters_duedate_range: str | None = None,
        filters_assignee_userid: int | None = None,
        filters_outcome_id: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealTasksResponse:
        """Retrieve a list of existing tasks

        Args:
            filters_title: The title to be assigned to the task
            filters_reltype: The name of the relating object (see relationships table)
            filters_relid: The id of the relational object for this task
            filters_status: Task status means complete or incomplete. 1 is complete and 0 is incomplete.
            filters_note: The content describing the task
            filters_duedate: Due date of the task
            filters_d_tasktypeid: The type of the task based on the available Task Types in the account
            filters_userid: User ID this task belongs to
            filters_due_after: Filter deal tasks that are due after a specific date
            fitlers_due_before: Filter deal tasks that are due before a specific date
            filters_duedate_range: Filter deal tasks that are due between specific date range (YYYY-MM-DD+YYYY-MM-DD
                format) or get categorized tasks (upcoming, scheduled, overdue values)
            filters_assignee_userid: The id of the user a task is assigned to
            filters_outcome_id: The id of a task outcome that the task belongs to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_tasks(
                filters_title=filters_title,
                filters_reltype=filters_reltype,
                filters_relid=filters_relid,
                filters_status=filters_status,
                filters_note=filters_note,
                filters_duedate=filters_duedate,
                filters_d_tasktypeid=filters_d_tasktypeid,
                filters_userid=filters_userid,
                filters_due_after=filters_due_after,
                fitlers_due_before=fitlers_due_before,
                filters_duedate_range=filters_duedate_range,
                filters_assignee_userid=filters_assignee_userid,
                filters_outcome_id=filters_outcome_id,
                request_options=request_options,
            ),
        )

    def move_deal_tasks_to_another_deal_task_type(
        self,
        id_: int,
        *,
        body: DealTasktypesDealTasksRequest | DealTasktypesDealTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealTasktypesDealTasksResponse:
        """Move tasks to a different task type

        Args:
            id_: Deal task type's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.move_deal_tasks_to_another_deal_task_type(
                id_, body=body, request_options=request_options
            ),
        )

    def move_deals_to_another_deal_stage(
        self,
        id_: int,
        *,
        body: DealStagesDealsRequest | DealStagesDealsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealStagesDealsResponse:
        """Move all deals in one stage to another stage

        Args:
            id_: Deal stage's id whose deals are to be moved to another deal stage
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``DealStagesDeals422ErrorMoveDealsToAnotherDealStage | RawError``."""
        return unwrap(
            self._with_raw_response.move_deals_to_another_deal_stage(id_, body=body, request_options=request_options)
        )

    def retrieve_a_custom_deal_field_meta(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> DealCustomFieldMetaResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the field to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``DealCustomFieldMeta404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_custom_deal_field_meta(id_, request_options=request_options))

    def retrieve_a_custom_deal_field_value(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> DealCustomFieldDataResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``DealCustomFieldData404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_custom_deal_field_value(id_, request_options=request_options))

    def retrieve_a_deal(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> DealsResponseRetrieveADeal:
        """Retrieve an existing deal

        Args:
            id_: The Deal's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_deal(id_, request_options=request_options))

    def retrieve_a_deal_stage(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> DealStagesResponseRetrieveADealStage:
        """Retrieve an existing stage

        Args:
            id_: Deal stage's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_deal_stage(id_, request_options=request_options))

    def retrieve_a_deal_task_type(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> DealTasktypesResponse:
        """Retrieve an existing task type

        Args:
            id_: Deal task type's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_deal_task_type(id_, request_options=request_options))

    def retrieve_a_pipeline(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DealGroupsResponseRetrieveAPipeline:
        """Retrieve an existing pipeline

        Args:
            id_: Pipeline's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_pipeline(id_, request_options=request_options))

    def retrieve_all_custom_deal_field_meta(
        self, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta:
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
            self._with_raw_response.retrieve_all_custom_deal_field_meta(limit=limit, request_options=request_options)
        )

    def retrieve_inaccessible_pipelines_by_user(
        self, deal_ids: list[int], user_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> DealGroupGetInaccessibleDealGroupsResponse:
        """Retrieve pipelines that given user doesn't have access to

        Args:
            deal_ids: Deal Ids
            user_id: User's Id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``DealGroupGetInaccessibleDealGroups422ErrorRetrieveInaccessiblePipelinesByUser |
                RawError``."""
        return unwrap(
            self._with_raw_response.retrieve_inaccessible_pipelines_by_user(
                deal_ids, user_id, request_options=request_options
            ),
        )

    def update_a_custom_deal_field_meta(
        self,
        id_: int,
        *,
        body: (
            DealCustomFieldMetaRequestUpdateACustomDealFieldMeta
            | DealCustomFieldMetaRequestUpdateACustomDealFieldMetaDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealCustomFieldMetaResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the custom field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``DealCustomFieldMeta404ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.update_a_custom_deal_field_meta(id_, body=body, request_options=request_options)
        )

    def update_a_custom_deal_field_value(
        self,
        id_: int,
        *,
        body: (
            DealCustomFieldDataRequestUpdateACustomDealFieldValue
            | DealCustomFieldDataRequestUpdateACustomDealFieldValueDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealCustomFieldDataResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the custom fields value to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 422 ``error`` is ``DealCustomFieldData404ErrorModel |
                DealCustomFieldData422ErrorUpdateACustomDealFieldValue | RawError``."""
        return unwrap(
            self._with_raw_response.update_a_custom_deal_field_value(id_, body=body, request_options=request_options)
        )

    def update_a_deal_new(
        self,
        id_: int,
        *,
        body: DealsRequestUpdateADealNew | DealsRequestUpdateADealNewDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Update an existing deal

        Args:
            id_: The Deal's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.update_a_deal_new(id_, body=body, request_options=request_options))

    def update_a_deal_note(
        self,
        id_: str,
        note_id: str,
        *,
        body: DealsNotesRequestUpdateADealNote | DealsNotesRequestUpdateADealNoteDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealsNotesResponseUpdateADealNote:
        """Update an existing note for a deal

        Args:
            id_: Deal's id to assign new note to
            note_id: Deal note's id to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_a_deal_note(id_, note_id, body=body, request_options=request_options)
        )

    def update_a_deal_stage(
        self,
        id_: int,
        *,
        reorder: int | None = None,
        body: DealStagesRequestUpdateADealStage | DealStagesRequestUpdateADealStageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealStagesResponse:
        """Update an existing stage

        Args:
            id_: Deal stage's id
            reorder: Whether to reorder stages within the pipeline after creating a new deal stage. Can be one of ``0``
                and ``1``. If set to ``1``, new order values will be assigned to all stages within the same pipeline. If
                deal stages with the same order exists, the stage with the highest ``id`` will be assigned with the
                lowest ``order``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.update_a_deal_stage(
                id_, reorder=reorder, body=body, request_options=request_options
            ),
        )

    def update_a_deal_task_type(
        self,
        id_: int,
        *,
        body: DealTasktypesRequestUpdateADealTaskType | DealTasktypesRequestUpdateADealTaskTypeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealTasktypesResponse:
        """Update an existing task type

        Args:
            id_: Deal task type's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.update_a_deal_task_type(id_, body=body, request_options=request_options))

    def update_a_pipeline(
        self,
        id_: int,
        *,
        body: DealGroupsRequestUpdateAPipeline | DealGroupsRequestUpdateAPipelineDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DealGroupsResponseUpdateAPipeline:
        """Update an existing pipeline

        Args:
            id_: Pipeline's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.update_a_pipeline(id_, body=body, request_options=request_options))

    def update_task(
        self,
        id_: int,
        *,
        body: DealTasksRequestUpdateTask | DealTasksRequestUpdateTaskDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Update an existing task

        Args:
            id_: The ID of the task
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.update_task(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DealsWithRawResponse:
        return self._with_raw_response


class AsyncDeals:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDealsWithRawResponse(client, server, auth)

    async def bulk_create_a_custom_deal_field_value(
        self,
        *,
        body: DealCustomFieldDataBulkCreateRequest | DealCustomFieldDataBulkCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealCustomFieldDataBulkCreateResponse:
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
            await self._with_raw_response.bulk_create_a_custom_deal_field_value(
                body=body, request_options=request_options
            ),
        )

    async def bulk_update_a_custom_field_value(
        self,
        *,
        body: DealCustomFieldDataBulkUpdateRequest | DealCustomFieldDataBulkUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealCustomFieldDataBulkUpdateResponse:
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
            await self._with_raw_response.bulk_update_a_custom_field_value(body=body, request_options=request_options)
        )

    async def bulk_update_deal_owners(
        self,
        *,
        body: DealsBulkUpdateRequest | DealsBulkUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealsBulkUpdateResponse:
        """Update an existing deal

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``DealsBulkUpdate422ErrorBulkUpdateDealOwners | RawError``."""
        return unwrap(await self._with_raw_response.bulk_update_deal_owners(body=body, request_options=request_options))

    async def create_a_deal_new(
        self,
        *,
        body: DealsRequest | DealsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Create a new deal

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.create_a_deal_new(body=body, request_options=request_options))

    async def create_a_deal_note(
        self,
        id_: str,
        *,
        body: DealsNotesRequest | DealsNotesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealsNotesResponse:
        """Create a new note for a deal

        Args:
            id_: The Deal's id to assign new note to
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_a_deal_note(id_, body=body, request_options=request_options))

    async def create_a_deal_role(
        self,
        *,
        body: DealRolesRequest | DealRolesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealRolesResponseCreateADealRole:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.create_a_deal_role(body=body, request_options=request_options))

    async def create_a_deal_stage(
        self,
        *,
        reorder: int | None = None,
        body: DealStagesRequest | DealStagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealStagesResponse:
        """Create a new stage for a pipeline

        Args:
            reorder: Whether to reorder stages within the pipeline after creating a new deal stage. Can be one of ``0``
                and ``1``. If set to ``1``, new order values will be assigned to all stages within the same pipeline. If
                deal stages with the same order exists, the stage with the highest ``id`` will be assigned with the
                lowest ``order``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.create_a_deal_stage(
                reorder=reorder, body=body, request_options=request_options
            ),
        )

    async def create_a_deal_task_type(
        self,
        *,
        body: DealTasktypesRequest | DealTasktypesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealTasktypesResponse:
        """Create a new task type

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.create_a_deal_task_type(body=body, request_options=request_options))

    async def create_a_pipeline(
        self,
        *,
        body: DealGroupsRequest | DealGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealGroupsResponse:
        """Create a new pipeline

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.create_a_pipeline(body=body, request_options=request_options))

    async def create_custom_deal_field_meta(
        self,
        *,
        body: DealCustomFieldMetaRequest | DealCustomFieldMetaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealCustomFieldMetaResponse:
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
            await self._with_raw_response.create_custom_deal_field_meta(body=body, request_options=request_options)
        )

    async def create_custom_deal_field_value(
        self,
        *,
        body: DealCustomFieldDataRequest | DealCustomFieldDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealCustomFieldDataResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``DealCustomFieldDataResponseCreateCustomDealFieldValueOneOf | RawError``."""
        return unwrap(
            await self._with_raw_response.create_custom_deal_field_value(body=body, request_options=request_options)
        )

    async def create_task(
        self,
        *,
        body: DealTasksRequest | DealTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Create a new task

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.create_task(body=body, request_options=request_options))

    async def delete_a_custom_deal_field_data(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealCustomFieldDataResponseDeleteACustomDealFieldData:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``DealCustomFieldData404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_a_custom_deal_field_data(id_, request_options=request_options)
        )

    async def delete_a_custom_deal_field_meta(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealCustomFieldMetaResponseDeleteACustomDealFieldMeta:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the field to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``DealCustomFieldMeta404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_a_custom_deal_field_meta(id_, request_options=request_options)
        )

    async def delete_a_deal(self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """Delete an existing deal

        Args:
            id_: The Deal's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_deal(id_, request_options=request_options))

    async def delete_a_deal_role(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: Deal role's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_deal_role(id_, request_options=request_options))

    async def delete_a_deal_stage(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing stage

        Args:
            id_: Deal stage's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_a_deal_stage(id_, request_options=request_options))

    async def delete_a_deal_task_type(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Delete an existing task type

        Args:
            id_: Deal task type's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: 403 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_deal_task_type(id_, request_options=request_options))

    async def delete_a_pipeline(self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Any:
        """Delete an existing pipeline

        Args:
            id_: Pipeline's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_a_pipeline(id_, request_options=request_options))

    async def delete_task(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing task

        Args:
            id_: The task id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.delete_task(id_, request_options=request_options))

    async def get_task(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealTasksResponseGetTask:
        """Retrieve an existing task

        Args:
            id_: The ID of the task
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_task(id_, request_options=request_options))

    async def list_all_custom_fielddata_field_values(
        self, *, filters_deal_id: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealCustomFieldDataResponseListAllCustomFielddataFieldValues:
        """Send a ``GET`` request.

        Args:
            filters_deal_id: Filter results by a specific deal (note that Id uses a capital I)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_custom_fielddata_field_values(
                filters_deal_id=filters_deal_id, request_options=request_options
            ),
        )

    async def list_all_deal_activities(
        self,
        *,
        exclude: str | None = None,
        deal: str | None = None,
        filters_data_type: str | None = None,
        filters_data_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """View a recent activity for Deals. A specific deal's activity can also be viewed using
        /api/3/deals/[dealID]/dealActivities.

        Args:
            exclude: Include this param to exclude "email", "connection_email", and "LinkData" activity types
            deal: Filter by deal ID
            filters_data_type: Enter any dataType (see Response Details) to filter by that type. Examples: "userid" or
                task" or "note"
            filters_data_id: Enter any dataId (see Response details) to filter by related object. Example "291" for a
                note with ID 291
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_deal_activities(
                exclude=exclude,
                deal=deal,
                filters_data_type=filters_data_type,
                filters_data_id=filters_data_id,
                request_options=request_options,
            ),
        )

    async def list_all_deal_roles(
        self, *, search: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealRolesResponse:
        """Send a ``GET`` request.

        Args:
            search: (optional string used to search for matching titles)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.list_all_deal_roles(search=search, request_options=request_options))

    async def list_all_deal_stages(
        self,
        *,
        filters_title: str | None = None,
        filters_d_groupid: str | None = None,
        orders_title: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealStagesResponseListAllDealStages:
        """Retrieve all existing stages

        Args:
            filters_title: Filter by deal stages' titles. Any stages whose titles partial-match the filter value are
                returned
            filters_d_groupid: Filter by pipeline's id
            orders_title: Order by deal stage's title
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_deal_stages(
                filters_title=filters_title,
                filters_d_groupid=filters_d_groupid,
                orders_title=orders_title,
                request_options=request_options,
            ),
        )

    async def list_all_deal_task_types(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealTasktypesResponseListAllDealTaskTypes:
        """Retrieve all existing task types

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.list_all_deal_task_types(request_options=request_options))

    async def list_all_deals(
        self,
        *,
        filters_search: str | None = None,
        filters_search_field: str | None = None,
        filters_title: str | None = None,
        filters_stage: int | None = None,
        filters_group: int | None = None,
        filters_status: int | None = None,
        filters_owner: int | None = None,
        filters_nextdate_range: str | None = None,
        filters_tag: str | None = None,
        filters_tasktype: str | None = None,
        filters_created_before: Date | None = None,
        filters_created_after: Date | None = None,
        filters_updated_before: Date | None = None,
        filters_updated_after: Date | None = None,
        filters_organization: int | None = None,
        filters_minimum_value: int | None = None,
        filters_maximum_value: int | None = None,
        filters_score_greater_than: str | None = None,
        filters_score_less_than: str | None = None,
        filters_score: str | None = None,
        orders_title: str | None = "ASC",
        orders_value: str | None = "ASC",
        orders_cdate: str | None = "ASC",
        orders_contact_name: str | None = "ASC",
        orders_contact_orgname: str | None = "ASC",
        orders_next_action: str | None = "ASC",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealsResponse:
        """Retrieve all existing deals

        Args:
            filters_search: Search text to use with ``search_field`` parameter.
            filters_search_field: Field to search for. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__.
            filters_title: Filter by deal's title
            filters_stage: Filter by deal's stage
            filters_group: Filter by deal's pipeline
            filters_status: Filter by deal's status. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__
            filters_owner: Filter by deal's owner
            filters_nextdate_range: Filter by deal's tasks due dates. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__
            filters_tag: Filter by tag names associated with deal's primary contact. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__.
            filters_tasktype: Filter by deals that have tasks with given type
            filters_created_before: Returns deals that are created less than given date
            filters_created_after: Returns deals that are created greater than or equal to given date
            filters_updated_before: Returns deals that are updated less than given date
            filters_updated_after: Returns deals that are updated greater than or equal to given date
            filters_organization: Filter by deal's primary contact's organization's id
            filters_minimum_value: In USD with dollar portion. Returns deals whose values are greater than or equal to
                given value
            filters_maximum_value: In USD with dollar portion. Returns deals whose values are less than or equal to
                given value
            filters_score_greater_than: In a format of ``<score_id>:<score_value>``. Returns deals whose score value is
                greater than given value
            filters_score_less_than: In a format of ``<score_id>:<score_value>``. Returns deals whose score value is
                less than given value
            filters_score: In a format of ``<score_id>:<score_value>``. Returns deals whose score value is equal to
                given value
            orders_title: Order by deal's title.
            orders_value: Order by deal's value.
            orders_cdate: Order by deal's created date.
            orders_contact_name: Order by deal's primary contact's first name.
            orders_contact_orgname: Order by deal's primary contact's organization name.
            orders_next_action: Order by deal's next task's due date first. Then append deals with no next task. Lastly
                append deals with overdue tasks. If dates are the same, order by deal's id.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_deals(
                filters_search=filters_search,
                filters_search_field=filters_search_field,
                filters_title=filters_title,
                filters_stage=filters_stage,
                filters_group=filters_group,
                filters_status=filters_status,
                filters_owner=filters_owner,
                filters_nextdate_range=filters_nextdate_range,
                filters_tag=filters_tag,
                filters_tasktype=filters_tasktype,
                filters_created_before=filters_created_before,
                filters_created_after=filters_created_after,
                filters_updated_before=filters_updated_before,
                filters_updated_after=filters_updated_after,
                filters_organization=filters_organization,
                filters_minimum_value=filters_minimum_value,
                filters_maximum_value=filters_maximum_value,
                filters_score_greater_than=filters_score_greater_than,
                filters_score_less_than=filters_score_less_than,
                filters_score=filters_score,
                orders_title=orders_title,
                orders_value=orders_value,
                orders_cdate=orders_cdate,
                orders_contact_name=orders_contact_name,
                orders_contact_orgname=orders_contact_orgname,
                orders_next_action=orders_next_action,
                request_options=request_options,
            ),
        )

    async def list_all_pipelines(
        self,
        *,
        filters_title: str | None = None,
        filters_have_stages: int | None = None,
        orders_title: str | None = "ASC",
        orders_popular: str | None = "ASC",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealGroupsResponseListAllPipelines:
        """Retrieve all existing pipelines

        Args:
            filters_title: Filter by pipeline's title. The filter matches any pipeline titles that contain the provided
                title (i.e. "Contact" matches all of "In Contact", "To Contact", and "Contact Pipeline").
            filters_have_stages: Filter by whether pipelines have deal stages. Can be either ``1`` or ``0``. If ``1``,
                only pipelines with at least one stage will be returned.
            orders_title: Order by Pipeline's title
            orders_popular: Order by number of deals each pipeline has. If pipelines have same number of deals,
                pipelines' created dates are used to determine the order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_pipelines(
                filters_title=filters_title,
                filters_have_stages=filters_have_stages,
                orders_title=orders_title,
                orders_popular=orders_popular,
                request_options=request_options,
            ),
        )

    async def list_all_tasks(
        self,
        *,
        filters_title: str | None = None,
        filters_reltype: str | None = None,
        filters_relid: int | None = None,
        filters_status: int | None = None,
        filters_note: str | None = None,
        filters_duedate: Date | None = None,
        filters_d_tasktypeid: int | None = None,
        filters_userid: int | None = None,
        filters_due_after: str | None = None,
        fitlers_due_before: str | None = None,
        filters_duedate_range: str | None = None,
        filters_assignee_userid: int | None = None,
        filters_outcome_id: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealTasksResponse:
        """Retrieve a list of existing tasks

        Args:
            filters_title: The title to be assigned to the task
            filters_reltype: The name of the relating object (see relationships table)
            filters_relid: The id of the relational object for this task
            filters_status: Task status means complete or incomplete. 1 is complete and 0 is incomplete.
            filters_note: The content describing the task
            filters_duedate: Due date of the task
            filters_d_tasktypeid: The type of the task based on the available Task Types in the account
            filters_userid: User ID this task belongs to
            filters_due_after: Filter deal tasks that are due after a specific date
            fitlers_due_before: Filter deal tasks that are due before a specific date
            filters_duedate_range: Filter deal tasks that are due between specific date range (YYYY-MM-DD+YYYY-MM-DD
                format) or get categorized tasks (upcoming, scheduled, overdue values)
            filters_assignee_userid: The id of the user a task is assigned to
            filters_outcome_id: The id of a task outcome that the task belongs to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_tasks(
                filters_title=filters_title,
                filters_reltype=filters_reltype,
                filters_relid=filters_relid,
                filters_status=filters_status,
                filters_note=filters_note,
                filters_duedate=filters_duedate,
                filters_d_tasktypeid=filters_d_tasktypeid,
                filters_userid=filters_userid,
                filters_due_after=filters_due_after,
                fitlers_due_before=fitlers_due_before,
                filters_duedate_range=filters_duedate_range,
                filters_assignee_userid=filters_assignee_userid,
                filters_outcome_id=filters_outcome_id,
                request_options=request_options,
            ),
        )

    async def move_deal_tasks_to_another_deal_task_type(
        self,
        id_: int,
        *,
        body: DealTasktypesDealTasksRequest | DealTasktypesDealTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealTasktypesDealTasksResponse:
        """Move tasks to a different task type

        Args:
            id_: Deal task type's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.move_deal_tasks_to_another_deal_task_type(
                id_, body=body, request_options=request_options
            ),
        )

    async def move_deals_to_another_deal_stage(
        self,
        id_: int,
        *,
        body: DealStagesDealsRequest | DealStagesDealsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealStagesDealsResponse:
        """Move all deals in one stage to another stage

        Args:
            id_: Deal stage's id whose deals are to be moved to another deal stage
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``DealStagesDeals422ErrorMoveDealsToAnotherDealStage | RawError``."""
        return unwrap(
            await self._with_raw_response.move_deals_to_another_deal_stage(
                id_, body=body, request_options=request_options
            ),
        )

    async def retrieve_a_custom_deal_field_meta(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealCustomFieldMetaResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the field to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``DealCustomFieldMeta404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_a_custom_deal_field_meta(id_, request_options=request_options)
        )

    async def retrieve_a_custom_deal_field_value(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealCustomFieldDataResponse:
        """Send a ``GET`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``DealCustomFieldData404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_a_custom_deal_field_value(id_, request_options=request_options)
        )

    async def retrieve_a_deal(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealsResponseRetrieveADeal:
        """Retrieve an existing deal

        Args:
            id_: The Deal's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_deal(id_, request_options=request_options))

    async def retrieve_a_deal_stage(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealStagesResponseRetrieveADealStage:
        """Retrieve an existing stage

        Args:
            id_: Deal stage's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_deal_stage(id_, request_options=request_options))

    async def retrieve_a_deal_task_type(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealTasktypesResponse:
        """Retrieve an existing task type

        Args:
            id_: Deal task type's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_deal_task_type(id_, request_options=request_options))

    async def retrieve_a_pipeline(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealGroupsResponseRetrieveAPipeline:
        """Retrieve an existing pipeline

        Args:
            id_: Pipeline's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_pipeline(id_, request_options=request_options))

    async def retrieve_all_custom_deal_field_meta(
        self, *, limit: int | None = 100, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta:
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
            await self._with_raw_response.retrieve_all_custom_deal_field_meta(
                limit=limit, request_options=request_options
            ),
        )

    async def retrieve_inaccessible_pipelines_by_user(
        self, deal_ids: list[int], user_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DealGroupGetInaccessibleDealGroupsResponse:
        """Retrieve pipelines that given user doesn't have access to

        Args:
            deal_ids: Deal Ids
            user_id: User's Id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``DealGroupGetInaccessibleDealGroups422ErrorRetrieveInaccessiblePipelinesByUser |
                RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_inaccessible_pipelines_by_user(
                deal_ids, user_id, request_options=request_options
            ),
        )

    async def update_a_custom_deal_field_meta(
        self,
        id_: int,
        *,
        body: (
            DealCustomFieldMetaRequestUpdateACustomDealFieldMeta
            | DealCustomFieldMetaRequestUpdateACustomDealFieldMetaDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealCustomFieldMetaResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the custom field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``DealCustomFieldMeta404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_custom_deal_field_meta(
                id_, body=body, request_options=request_options
            ),
        )

    async def update_a_custom_deal_field_value(
        self,
        id_: int,
        *,
        body: (
            DealCustomFieldDataRequestUpdateACustomDealFieldValue
            | DealCustomFieldDataRequestUpdateACustomDealFieldValueDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealCustomFieldDataResponse:
        """Send a ``PUT`` request.

        Args:
            id_: ID of the custom fields value to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 422 ``error`` is ``DealCustomFieldData404ErrorModel |
                DealCustomFieldData422ErrorUpdateACustomDealFieldValue | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_custom_deal_field_value(
                id_, body=body, request_options=request_options
            ),
        )

    async def update_a_deal_new(
        self,
        id_: int,
        *,
        body: DealsRequestUpdateADealNew | DealsRequestUpdateADealNewDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Update an existing deal

        Args:
            id_: The Deal's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.update_a_deal_new(id_, body=body, request_options=request_options))

    async def update_a_deal_note(
        self,
        id_: str,
        note_id: str,
        *,
        body: DealsNotesRequestUpdateADealNote | DealsNotesRequestUpdateADealNoteDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealsNotesResponseUpdateADealNote:
        """Update an existing note for a deal

        Args:
            id_: Deal's id to assign new note to
            note_id: Deal note's id to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_deal_note(id_, note_id, body=body, request_options=request_options)
        )

    async def update_a_deal_stage(
        self,
        id_: int,
        *,
        reorder: int | None = None,
        body: DealStagesRequestUpdateADealStage | DealStagesRequestUpdateADealStageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealStagesResponse:
        """Update an existing stage

        Args:
            id_: Deal stage's id
            reorder: Whether to reorder stages within the pipeline after creating a new deal stage. Can be one of ``0``
                and ``1``. If set to ``1``, new order values will be assigned to all stages within the same pipeline. If
                deal stages with the same order exists, the stage with the highest ``id`` will be assigned with the
                lowest ``order``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_deal_stage(
                id_, reorder=reorder, body=body, request_options=request_options
            ),
        )

    async def update_a_deal_task_type(
        self,
        id_: int,
        *,
        body: DealTasktypesRequestUpdateADealTaskType | DealTasktypesRequestUpdateADealTaskTypeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealTasktypesResponse:
        """Update an existing task type

        Args:
            id_: Deal task type's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_deal_task_type(id_, body=body, request_options=request_options)
        )

    async def update_a_pipeline(
        self,
        id_: int,
        *,
        body: DealGroupsRequestUpdateAPipeline | DealGroupsRequestUpdateAPipelineDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DealGroupsResponseUpdateAPipeline:
        """Update an existing pipeline

        Args:
            id_: Pipeline's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.update_a_pipeline(id_, body=body, request_options=request_options))

    async def update_task(
        self,
        id_: int,
        *,
        body: DealTasksRequestUpdateTask | DealTasksRequestUpdateTaskDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Update an existing task

        Args:
            id_: The ID of the task
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            201

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.update_task(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDealsWithRawResponse:
        return self._with_raw_response


class DealsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def bulk_create_a_custom_deal_field_value(
        self,
        *,
        body: DealCustomFieldDataBulkCreateRequest | DealCustomFieldDataBulkCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealCustomFieldDataBulkCreateResponse, RawError]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealCustomFieldData/bulkCreate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealCustomFieldDataBulkCreateRequest | DealCustomFieldDataBulkCreateRequestDict | None](
                body
            ),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealCustomFieldDataBulkCreateResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def bulk_update_a_custom_field_value(
        self,
        *,
        body: DealCustomFieldDataBulkUpdateRequest | DealCustomFieldDataBulkUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealCustomFieldDataBulkUpdateResponse, RawError]:
        """Send a ``PATCH`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/dealCustomFieldData/bulkUpdate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealCustomFieldDataBulkUpdateRequest | DealCustomFieldDataBulkUpdateRequestDict | None](
                body
            ),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealCustomFieldDataBulkUpdateResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def bulk_update_deal_owners(
        self,
        *,
        body: DealsBulkUpdateRequest | DealsBulkUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealsBulkUpdateResponse, BulkUpdateDealOwnersErrorBody]:
        """Update an existing deal

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/deals/bulkUpdate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealsBulkUpdateRequest | DealsBulkUpdateRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealsBulkUpdateResponse],
            error_mapper=bulk_update_deal_owners_error_mapper,
            request_options=request_options,
        )

    def create_a_deal_new(
        self,
        *,
        body: DealsRequest | DealsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, CreateADealNewErrorBody]:
        """Create a new deal

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/deals"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealsRequest | DealsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=create_a_deal_new_error_mapper,
            request_options=request_options,
        )

    def create_a_deal_note(
        self,
        id_: str,
        *,
        body: DealsNotesRequest | DealsNotesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealsNotesResponse, RawError]:
        """Create a new note for a deal

        Args:
            id_: The Deal's id to assign new note to
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/deals/{id}/notes"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealsNotesRequest | DealsNotesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealsNotesResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_a_deal_role(
        self,
        *,
        body: DealRolesRequest | DealRolesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealRolesResponseCreateADealRole, CreateADealRoleErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealRoles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealRolesRequest | DealRolesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealRolesResponseCreateADealRole],
            error_mapper=create_a_deal_role_error_mapper,
            request_options=request_options,
        )

    def create_a_deal_stage(
        self,
        *,
        reorder: int | None = None,
        body: DealStagesRequest | DealStagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealStagesResponse, CreateADealStageErrorBody]:
        """Create a new stage for a pipeline

        Args:
            reorder: Whether to reorder stages within the pipeline after creating a new deal stage. Can be one of ``0``
                and ``1``. If set to ``1``, new order values will be assigned to all stages within the same pipeline. If
                deal stages with the same order exists, the stage with the highest ``id`` will be assigned with the
                lowest ``order``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealStages"),
            query_params=[param[int | None]("reorder", reorder)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealStagesRequest | DealStagesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealStagesResponse],
            error_mapper=create_a_deal_stage_error_mapper,
            request_options=request_options,
        )

    def create_a_deal_task_type(
        self,
        *,
        body: DealTasktypesRequest | DealTasktypesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealTasktypesResponse, CreateADealTaskTypeErrorBody]:
        """Create a new task type

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealTasktypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealTasktypesRequest | DealTasktypesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealTasktypesResponse],
            error_mapper=create_a_deal_task_type_error_mapper,
            request_options=request_options,
        )

    def create_a_pipeline(
        self,
        *,
        body: DealGroupsRequest | DealGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealGroupsResponse, CreateAPipelineErrorBody]:
        """Create a new pipeline

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealGroupsRequest | DealGroupsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealGroupsResponse],
            error_mapper=create_a_pipeline_error_mapper,
            request_options=request_options,
        )

    def create_custom_deal_field_meta(
        self,
        *,
        body: DealCustomFieldMetaRequest | DealCustomFieldMetaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealCustomFieldMetaResponse, CreateCustomDealFieldMetaErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealCustomFieldMeta"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealCustomFieldMetaRequest | DealCustomFieldMetaRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealCustomFieldMetaResponse],
            error_mapper=create_custom_deal_field_meta_error_mapper,
            request_options=request_options,
        )

    def create_custom_deal_field_value(
        self,
        *,
        body: DealCustomFieldDataRequest | DealCustomFieldDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealCustomFieldDataResponse, CreateCustomDealFieldValueErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealCustomFieldData"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealCustomFieldDataRequest | DealCustomFieldDataRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealCustomFieldDataResponse],
            error_mapper=create_custom_deal_field_value_error_mapper,
            request_options=request_options,
        )

    def create_task(
        self,
        *,
        body: DealTasksRequest | DealTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, CreateTaskErrorBody]:
        """Create a new task

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealTasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealTasksRequest | DealTasksRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=create_task_error_mapper,
            request_options=request_options,
        )

    def delete_a_custom_deal_field_data(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealCustomFieldDataResponseDeleteACustomDealFieldData, DeleteACustomDealFieldDataErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealCustomFieldData/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealCustomFieldDataResponseDeleteACustomDealFieldData],
            error_mapper=delete_a_custom_deal_field_data_error_mapper,
            request_options=request_options,
        )

    def delete_a_custom_deal_field_meta(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealCustomFieldMetaResponseDeleteACustomDealFieldMeta, DeleteACustomDealFieldMetaErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the field to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealCustomFieldMeta/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealCustomFieldMetaResponseDeleteACustomDealFieldMeta],
            error_mapper=delete_a_custom_deal_field_meta_error_mapper,
            request_options=request_options,
        )

    def delete_a_deal(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, DeleteADealErrorBody]:
        """Delete an existing deal

        Args:
            id_: The Deal's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/deals/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=delete_a_deal_error_mapper,
            request_options=request_options,
        )

    def delete_a_deal_role(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteADealRoleErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: Deal role's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealRoles/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_a_deal_role_error_mapper,
            request_options=request_options,
        )

    def delete_a_deal_stage(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete an existing stage

        Args:
            id_: Deal stage's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealStages/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_a_deal_task_type(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteADealTaskTypeErrorBody]:
        """Delete an existing task type

        Args:
            id_: Deal task type's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealTasktypes/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=empty_response,
            error_mapper=delete_a_deal_task_type_error_mapper,
            request_options=request_options,
        )

    def delete_a_pipeline(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Delete an existing pipeline

        Args:
            id_: Pipeline's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealGroups/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_task(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTaskErrorBody]:
        """Delete an existing task

        Args:
            id_: The task id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealTasks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_task_error_mapper,
            request_options=request_options,
        )

    def get_task(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealTasksResponseGetTask, GetTaskErrorBody]:
        """Retrieve an existing task

        Args:
            id_: The ID of the task
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealTasks/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealTasksResponseGetTask],
            error_mapper=get_task_error_mapper,
            request_options=request_options,
        )

    def list_all_custom_fielddata_field_values(
        self, *, filters_deal_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealCustomFieldDataResponseListAllCustomFielddataFieldValues, RawError]:
        """Send a ``GET`` request.

        Args:
            filters_deal_id: Filter results by a specific deal (note that Id uses a capital I)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealCustomFieldData"),
            query_params=[param[str | None]("filters[dealId]", filters_deal_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealCustomFieldDataResponseListAllCustomFielddataFieldValues],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_all_deal_activities(
        self,
        *,
        exclude: str | None = None,
        deal: str | None = None,
        filters_data_type: str | None = None,
        filters_data_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, ListAllDealActivitiesErrorBody]:
        """View a recent activity for Deals. A specific deal's activity can also be viewed using
        /api/3/deals/[dealID]/dealActivities.

        Args:
            exclude: Include this param to exclude "email", "connection_email", and "LinkData" activity types
            deal: Filter by deal ID
            filters_data_type: Enter any dataType (see Response Details) to filter by that type. Examples: "userid" or
                task" or "note"
            filters_data_id: Enter any dataId (see Response details) to filter by related object. Example "291" for a
                note with ID 291
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealActivities"),
            query_params=[
                param[str | None]("exclude", exclude),
                param[str | None]("deal", deal),
                param[str | None]("filters[data_type]", filters_data_type),
                param[str | None]("filters[data_id]", filters_data_id),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=list_all_deal_activities_error_mapper,
            request_options=request_options,
        )

    def list_all_deal_roles(
        self, *, search: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealRolesResponse, ListAllDealRolesErrorBody]:
        """Send a ``GET`` request.

        Args:
            search: (optional string used to search for matching titles)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealRoles"),
            query_params=[param[str | None]("search", search)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealRolesResponse],
            error_mapper=list_all_deal_roles_error_mapper,
            request_options=request_options,
        )

    def list_all_deal_stages(
        self,
        *,
        filters_title: str | None = None,
        filters_d_groupid: str | None = None,
        orders_title: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealStagesResponseListAllDealStages, ListAllDealStagesErrorBody]:
        """Retrieve all existing stages

        Args:
            filters_title: Filter by deal stages' titles. Any stages whose titles partial-match the filter value are
                returned
            filters_d_groupid: Filter by pipeline's id
            orders_title: Order by deal stage's title
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealStages"),
            query_params=[
                param[str | None]("filters[title]", filters_title),
                param[str | None]("filters[d_groupid]", filters_d_groupid),
                param[str | None]("orders[title]", orders_title),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealStagesResponseListAllDealStages],
            error_mapper=list_all_deal_stages_error_mapper,
            request_options=request_options,
        )

    def list_all_deal_task_types(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealTasktypesResponseListAllDealTaskTypes, ListAllDealTaskTypesErrorBody]:
        """Retrieve all existing task types

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealTasktypes"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealTasktypesResponseListAllDealTaskTypes],
            error_mapper=list_all_deal_task_types_error_mapper,
            request_options=request_options,
        )

    def list_all_deals(
        self,
        *,
        filters_search: str | None = None,
        filters_search_field: str | None = None,
        filters_title: str | None = None,
        filters_stage: int | None = None,
        filters_group: int | None = None,
        filters_status: int | None = None,
        filters_owner: int | None = None,
        filters_nextdate_range: str | None = None,
        filters_tag: str | None = None,
        filters_tasktype: str | None = None,
        filters_created_before: Date | None = None,
        filters_created_after: Date | None = None,
        filters_updated_before: Date | None = None,
        filters_updated_after: Date | None = None,
        filters_organization: int | None = None,
        filters_minimum_value: int | None = None,
        filters_maximum_value: int | None = None,
        filters_score_greater_than: str | None = None,
        filters_score_less_than: str | None = None,
        filters_score: str | None = None,
        orders_title: str | None = "ASC",
        orders_value: str | None = "ASC",
        orders_cdate: str | None = "ASC",
        orders_contact_name: str | None = "ASC",
        orders_contact_orgname: str | None = "ASC",
        orders_next_action: str | None = "ASC",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealsResponse, ListAllDealsErrorBody]:
        """Retrieve all existing deals

        Args:
            filters_search: Search text to use with ``search_field`` parameter.
            filters_search_field: Field to search for. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__.
            filters_title: Filter by deal's title
            filters_stage: Filter by deal's stage
            filters_group: Filter by deal's pipeline
            filters_status: Filter by deal's status. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__
            filters_owner: Filter by deal's owner
            filters_nextdate_range: Filter by deal's tasks due dates. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__
            filters_tag: Filter by tag names associated with deal's primary contact. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__.
            filters_tasktype: Filter by deals that have tasks with given type
            filters_created_before: Returns deals that are created less than given date
            filters_created_after: Returns deals that are created greater than or equal to given date
            filters_updated_before: Returns deals that are updated less than given date
            filters_updated_after: Returns deals that are updated greater than or equal to given date
            filters_organization: Filter by deal's primary contact's organization's id
            filters_minimum_value: In USD with dollar portion. Returns deals whose values are greater than or equal to
                given value
            filters_maximum_value: In USD with dollar portion. Returns deals whose values are less than or equal to
                given value
            filters_score_greater_than: In a format of ``<score_id>:<score_value>``. Returns deals whose score value is
                greater than given value
            filters_score_less_than: In a format of ``<score_id>:<score_value>``. Returns deals whose score value is
                less than given value
            filters_score: In a format of ``<score_id>:<score_value>``. Returns deals whose score value is equal to
                given value
            orders_title: Order by deal's title.
            orders_value: Order by deal's value.
            orders_cdate: Order by deal's created date.
            orders_contact_name: Order by deal's primary contact's first name.
            orders_contact_orgname: Order by deal's primary contact's organization name.
            orders_next_action: Order by deal's next task's due date first. Then append deals with no next task. Lastly
                append deals with overdue tasks. If dates are the same, order by deal's id.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/deals"),
            query_params=[
                param[str | None]("filters[search]", filters_search),
                param[str | None]("filters[search_field]", filters_search_field),
                param[str | None]("filters[title]", filters_title),
                param[int | None]("filters[stage]", filters_stage),
                param[int | None]("filters[group]", filters_group),
                param[int | None]("filters[status]", filters_status),
                param[int | None]("filters[owner]", filters_owner),
                param[str | None]("filters[nextdate_range]", filters_nextdate_range),
                param[str | None]("filters[tag]", filters_tag),
                param[str | None]("filters[tasktype]", filters_tasktype),
                param[Date | None]("filters[created_before]", filters_created_before),
                param[Date | None]("filters[created_after]", filters_created_after),
                param[Date | None]("filters[updated_before]", filters_updated_before),
                param[Date | None]("filters[updated_after]", filters_updated_after),
                param[int | None]("filters[organization]", filters_organization),
                param[int | None]("filters[minimum_value]", filters_minimum_value),
                param[int | None]("filters[maximum_value]", filters_maximum_value),
                param[str | None]("filters[score_greater_than]", filters_score_greater_than),
                param[str | None]("filters[score_less_than]", filters_score_less_than),
                param[str | None]("filters[score]", filters_score),
                param[str | None]("orders[title]", orders_title),
                param[str | None]("orders[value]", orders_value),
                param[str | None]("orders[cdate]", orders_cdate),
                param[str | None]("orders[contact_name]", orders_contact_name),
                param[str | None]("orders[contact_orgname]", orders_contact_orgname),
                param[str | None]("orders[next-action]", orders_next_action),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealsResponse],
            error_mapper=list_all_deals_error_mapper,
            request_options=request_options,
        )

    def list_all_pipelines(
        self,
        *,
        filters_title: str | None = None,
        filters_have_stages: int | None = None,
        orders_title: str | None = "ASC",
        orders_popular: str | None = "ASC",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealGroupsResponseListAllPipelines, ListAllPipelinesErrorBody]:
        """Retrieve all existing pipelines

        Args:
            filters_title: Filter by pipeline's title. The filter matches any pipeline titles that contain the provided
                title (i.e. "Contact" matches all of "In Contact", "To Contact", and "Contact Pipeline").
            filters_have_stages: Filter by whether pipelines have deal stages. Can be either ``1`` or ``0``. If ``1``,
                only pipelines with at least one stage will be returned.
            orders_title: Order by Pipeline's title
            orders_popular: Order by number of deals each pipeline has. If pipelines have same number of deals,
                pipelines' created dates are used to determine the order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealGroups"),
            query_params=[
                param[str | None]("filters[title]", filters_title),
                param[int | None]("filters[have_stages]", filters_have_stages),
                param[str | None]("orders[title]", orders_title),
                param[str | None]("orders[popular]", orders_popular),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealGroupsResponseListAllPipelines],
            error_mapper=list_all_pipelines_error_mapper,
            request_options=request_options,
        )

    def list_all_tasks(
        self,
        *,
        filters_title: str | None = None,
        filters_reltype: str | None = None,
        filters_relid: int | None = None,
        filters_status: int | None = None,
        filters_note: str | None = None,
        filters_duedate: Date | None = None,
        filters_d_tasktypeid: int | None = None,
        filters_userid: int | None = None,
        filters_due_after: str | None = None,
        fitlers_due_before: str | None = None,
        filters_duedate_range: str | None = None,
        filters_assignee_userid: int | None = None,
        filters_outcome_id: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealTasksResponse, ListAllTasksErrorBody]:
        """Retrieve a list of existing tasks

        Args:
            filters_title: The title to be assigned to the task
            filters_reltype: The name of the relating object (see relationships table)
            filters_relid: The id of the relational object for this task
            filters_status: Task status means complete or incomplete. 1 is complete and 0 is incomplete.
            filters_note: The content describing the task
            filters_duedate: Due date of the task
            filters_d_tasktypeid: The type of the task based on the available Task Types in the account
            filters_userid: User ID this task belongs to
            filters_due_after: Filter deal tasks that are due after a specific date
            fitlers_due_before: Filter deal tasks that are due before a specific date
            filters_duedate_range: Filter deal tasks that are due between specific date range (YYYY-MM-DD+YYYY-MM-DD
                format) or get categorized tasks (upcoming, scheduled, overdue values)
            filters_assignee_userid: The id of the user a task is assigned to
            filters_outcome_id: The id of a task outcome that the task belongs to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealTasks"),
            query_params=[
                param[str | None]("filters[title]", filters_title),
                param[str | None]("filters[reltype]", filters_reltype),
                param[int | None]("filters[relid]", filters_relid),
                param[int | None]("filters[status]", filters_status),
                param[str | None]("filters[note]", filters_note),
                param[Date | None]("filters[duedate]", filters_duedate),
                param[int | None]("filters[d_tasktypeid]", filters_d_tasktypeid),
                param[int | None]("filters[userid]", filters_userid),
                param[str | None]("filters[due_after]", filters_due_after),
                param[str | None]("Fitlers[due_before]", fitlers_due_before),
                param[str | None]("filters[duedate_range]", filters_duedate_range),
                param[int | None]("filters[assignee_userid]", filters_assignee_userid),
                param[int | None]("filters[outcome_id]", filters_outcome_id),
            ],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealTasksResponse],
            error_mapper=list_all_tasks_error_mapper,
            request_options=request_options,
        )

    def move_deal_tasks_to_another_deal_task_type(
        self,
        id_: int,
        *,
        body: DealTasktypesDealTasksRequest | DealTasktypesDealTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealTasktypesDealTasksResponse, MoveDealTasksToAnotherDealTaskTypeErrorBody]:
        """Move tasks to a different task type

        Args:
            id_: Deal task type's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/dealTasktypes/{id}/dealTasks"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealTasktypesDealTasksRequest | DealTasktypesDealTasksRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealTasktypesDealTasksResponse],
            error_mapper=move_deal_tasks_to_another_deal_task_type_error_mapper,
            request_options=request_options,
        )

    def move_deals_to_another_deal_stage(
        self,
        id_: int,
        *,
        body: DealStagesDealsRequest | DealStagesDealsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealStagesDealsResponse, MoveDealsToAnotherDealStageErrorBody]:
        """Move all deals in one stage to another stage

        Args:
            id_: Deal stage's id whose deals are to be moved to another deal stage
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/dealStages/{id}/deals"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealStagesDealsRequest | DealStagesDealsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealStagesDealsResponse],
            error_mapper=move_deals_to_another_deal_stage_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_custom_deal_field_meta(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealCustomFieldMetaResponse, RetrieveACustomDealFieldMetaErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the field to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealCustomFieldMeta/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealCustomFieldMetaResponse],
            error_mapper=retrieve_a_custom_deal_field_meta_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_custom_deal_field_value(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealCustomFieldDataResponse, RetrieveACustomDealFieldValueErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealCustomFieldData/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealCustomFieldDataResponse],
            error_mapper=retrieve_a_custom_deal_field_value_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_deal(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealsResponseRetrieveADeal, RawError]:
        """Retrieve an existing deal

        Args:
            id_: The Deal's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/deals/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealsResponseRetrieveADeal],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def retrieve_a_deal_stage(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealStagesResponseRetrieveADealStage, RetrieveADealStageErrorBody]:
        """Retrieve an existing stage

        Args:
            id_: Deal stage's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealStages/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealStagesResponseRetrieveADealStage],
            error_mapper=retrieve_a_deal_stage_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_deal_task_type(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealTasktypesResponse, RetrieveADealTaskTypeErrorBody]:
        """Retrieve an existing task type

        Args:
            id_: Deal task type's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealTasktypes/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealTasktypesResponse],
            error_mapper=retrieve_a_deal_task_type_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_pipeline(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealGroupsResponseRetrieveAPipeline, RetrieveAPipelineErrorBody]:
        """Retrieve an existing pipeline

        Args:
            id_: Pipeline's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealGroups/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealGroupsResponseRetrieveAPipeline],
            error_mapper=retrieve_a_pipeline_error_mapper,
            request_options=request_options,
        )

    def retrieve_all_custom_deal_field_meta(
        self, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta, RawError]:
        """Send a ``GET`` request.

        Args:
            limit: The number of fields returned per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealCustomFieldMeta"),
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def retrieve_inaccessible_pipelines_by_user(
        self, deal_ids: list[int], user_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DealGroupGetInaccessibleDealGroupsResponse, RetrieveInaccessiblePipelinesByUserErrorBody]:
        """Retrieve pipelines that given user doesn't have access to

        Args:
            deal_ids: Deal Ids
            user_id: User's Id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealGroup/get_inaccessible_deal_groups"),
            query_params=[param[list[int]]("dealIds[]", deal_ids), param[int]("userId", user_id)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealGroupGetInaccessibleDealGroupsResponse],
            error_mapper=retrieve_inaccessible_pipelines_by_user_error_mapper,
            request_options=request_options,
        )

    def update_a_custom_deal_field_meta(
        self,
        id_: int,
        *,
        body: (
            DealCustomFieldMetaRequestUpdateACustomDealFieldMeta
            | DealCustomFieldMetaRequestUpdateACustomDealFieldMetaDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealCustomFieldMetaResponse, UpdateACustomDealFieldMetaErrorBody]:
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
            url_template=self._server.default("/dealCustomFieldMeta/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DealCustomFieldMetaRequestUpdateACustomDealFieldMeta
                    | DealCustomFieldMetaRequestUpdateACustomDealFieldMetaDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealCustomFieldMetaResponse],
            error_mapper=update_a_custom_deal_field_meta_error_mapper,
            request_options=request_options,
        )

    def update_a_custom_deal_field_value(
        self,
        id_: int,
        *,
        body: (
            DealCustomFieldDataRequestUpdateACustomDealFieldValue
            | DealCustomFieldDataRequestUpdateACustomDealFieldValueDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealCustomFieldDataResponse, UpdateACustomDealFieldValueErrorBody]:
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
            url_template=self._server.default("/dealCustomFieldData/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DealCustomFieldDataRequestUpdateACustomDealFieldValue
                    | DealCustomFieldDataRequestUpdateACustomDealFieldValueDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealCustomFieldDataResponse],
            error_mapper=update_a_custom_deal_field_value_error_mapper,
            request_options=request_options,
        )

    def update_a_deal_new(
        self,
        id_: int,
        *,
        body: DealsRequestUpdateADealNew | DealsRequestUpdateADealNewDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, UpdateADealNewErrorBody]:
        """Update an existing deal

        Args:
            id_: The Deal's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/deals/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealsRequestUpdateADealNew | DealsRequestUpdateADealNewDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=update_a_deal_new_error_mapper,
            request_options=request_options,
        )

    def update_a_deal_note(
        self,
        id_: str,
        note_id: str,
        *,
        body: DealsNotesRequestUpdateADealNote | DealsNotesRequestUpdateADealNoteDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealsNotesResponseUpdateADealNote, RawError]:
        """Update an existing note for a deal

        Args:
            id_: Deal's id to assign new note to
            note_id: Deal note's id to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/deals/{id}/notes/{noteId}"),
            path_params=[param[str]("id", id_), param[str]("noteId", note_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealsNotesRequestUpdateADealNote | DealsNotesRequestUpdateADealNoteDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealsNotesResponseUpdateADealNote],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_a_deal_stage(
        self,
        id_: int,
        *,
        reorder: int | None = None,
        body: DealStagesRequestUpdateADealStage | DealStagesRequestUpdateADealStageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealStagesResponse, UpdateADealStageErrorBody]:
        """Update an existing stage

        Args:
            id_: Deal stage's id
            reorder: Whether to reorder stages within the pipeline after creating a new deal stage. Can be one of ``0``
                and ``1``. If set to ``1``, new order values will be assigned to all stages within the same pipeline. If
                deal stages with the same order exists, the stage with the highest ``id`` will be assigned with the
                lowest ``order``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/dealStages/{id}"),
            path_params=[param[int]("id", id_)],
            query_params=[param[int | None]("reorder", reorder)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealStagesRequestUpdateADealStage | DealStagesRequestUpdateADealStageDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealStagesResponse],
            error_mapper=update_a_deal_stage_error_mapper,
            request_options=request_options,
        )

    def update_a_deal_task_type(
        self,
        id_: int,
        *,
        body: DealTasktypesRequestUpdateADealTaskType | DealTasktypesRequestUpdateADealTaskTypeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealTasktypesResponse, UpdateADealTaskTypeErrorBody]:
        """Update an existing task type

        Args:
            id_: Deal task type's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/dealTasktypes/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DealTasktypesRequestUpdateADealTaskType | DealTasktypesRequestUpdateADealTaskTypeDict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealTasktypesResponse],
            error_mapper=update_a_deal_task_type_error_mapper,
            request_options=request_options,
        )

    def update_a_pipeline(
        self,
        id_: int,
        *,
        body: DealGroupsRequestUpdateAPipeline | DealGroupsRequestUpdateAPipelineDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DealGroupsResponseUpdateAPipeline, UpdateAPipelineErrorBody]:
        """Update an existing pipeline

        Args:
            id_: Pipeline's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/dealGroups/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealGroupsRequestUpdateAPipeline | DealGroupsRequestUpdateAPipelineDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[DealGroupsResponseUpdateAPipeline],
            error_mapper=update_a_pipeline_error_mapper,
            request_options=request_options,
        )

    def update_task(
        self,
        id_: int,
        *,
        body: DealTasksRequestUpdateTask | DealTasksRequestUpdateTaskDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, UpdateTaskErrorBody]:
        """Update an existing task

        Args:
            id_: The ID of the task
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/dealTasks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealTasksRequestUpdateTask | DealTasksRequestUpdateTaskDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=update_task_error_mapper,
            request_options=request_options,
        )


class AsyncDealsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def bulk_create_a_custom_deal_field_value(
        self,
        *,
        body: DealCustomFieldDataBulkCreateRequest | DealCustomFieldDataBulkCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealCustomFieldDataBulkCreateResponse, RawError]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealCustomFieldData/bulkCreate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealCustomFieldDataBulkCreateRequest | DealCustomFieldDataBulkCreateRequestDict | None](
                body
            ),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealCustomFieldDataBulkCreateResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def bulk_update_a_custom_field_value(
        self,
        *,
        body: DealCustomFieldDataBulkUpdateRequest | DealCustomFieldDataBulkUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealCustomFieldDataBulkUpdateResponse, RawError]:
        """Send a ``PATCH`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/dealCustomFieldData/bulkUpdate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealCustomFieldDataBulkUpdateRequest | DealCustomFieldDataBulkUpdateRequestDict | None](
                body
            ),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealCustomFieldDataBulkUpdateResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def bulk_update_deal_owners(
        self,
        *,
        body: DealsBulkUpdateRequest | DealsBulkUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealsBulkUpdateResponse, BulkUpdateDealOwnersErrorBody]:
        """Update an existing deal

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/deals/bulkUpdate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealsBulkUpdateRequest | DealsBulkUpdateRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealsBulkUpdateResponse],
            error_mapper=bulk_update_deal_owners_error_mapper,
            request_options=request_options,
        )

    async def create_a_deal_new(
        self,
        *,
        body: DealsRequest | DealsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, CreateADealNewErrorBody]:
        """Create a new deal

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/deals"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealsRequest | DealsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=create_a_deal_new_error_mapper,
            request_options=request_options,
        )

    async def create_a_deal_note(
        self,
        id_: str,
        *,
        body: DealsNotesRequest | DealsNotesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealsNotesResponse, RawError]:
        """Create a new note for a deal

        Args:
            id_: The Deal's id to assign new note to
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/deals/{id}/notes"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealsNotesRequest | DealsNotesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealsNotesResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_a_deal_role(
        self,
        *,
        body: DealRolesRequest | DealRolesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealRolesResponseCreateADealRole, CreateADealRoleErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealRoles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealRolesRequest | DealRolesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealRolesResponseCreateADealRole],
            error_mapper=create_a_deal_role_error_mapper,
            request_options=request_options,
        )

    async def create_a_deal_stage(
        self,
        *,
        reorder: int | None = None,
        body: DealStagesRequest | DealStagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealStagesResponse, CreateADealStageErrorBody]:
        """Create a new stage for a pipeline

        Args:
            reorder: Whether to reorder stages within the pipeline after creating a new deal stage. Can be one of ``0``
                and ``1``. If set to ``1``, new order values will be assigned to all stages within the same pipeline. If
                deal stages with the same order exists, the stage with the highest ``id`` will be assigned with the
                lowest ``order``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealStages"),
            query_params=[param[int | None]("reorder", reorder)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealStagesRequest | DealStagesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealStagesResponse],
            error_mapper=create_a_deal_stage_error_mapper,
            request_options=request_options,
        )

    async def create_a_deal_task_type(
        self,
        *,
        body: DealTasktypesRequest | DealTasktypesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealTasktypesResponse, CreateADealTaskTypeErrorBody]:
        """Create a new task type

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealTasktypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealTasktypesRequest | DealTasktypesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealTasktypesResponse],
            error_mapper=create_a_deal_task_type_error_mapper,
            request_options=request_options,
        )

    async def create_a_pipeline(
        self,
        *,
        body: DealGroupsRequest | DealGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealGroupsResponse, CreateAPipelineErrorBody]:
        """Create a new pipeline

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealGroupsRequest | DealGroupsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealGroupsResponse],
            error_mapper=create_a_pipeline_error_mapper,
            request_options=request_options,
        )

    async def create_custom_deal_field_meta(
        self,
        *,
        body: DealCustomFieldMetaRequest | DealCustomFieldMetaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealCustomFieldMetaResponse, CreateCustomDealFieldMetaErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealCustomFieldMeta"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealCustomFieldMetaRequest | DealCustomFieldMetaRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealCustomFieldMetaResponse],
            error_mapper=create_custom_deal_field_meta_error_mapper,
            request_options=request_options,
        )

    async def create_custom_deal_field_value(
        self,
        *,
        body: DealCustomFieldDataRequest | DealCustomFieldDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealCustomFieldDataResponse, CreateCustomDealFieldValueErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealCustomFieldData"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealCustomFieldDataRequest | DealCustomFieldDataRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealCustomFieldDataResponse],
            error_mapper=create_custom_deal_field_value_error_mapper,
            request_options=request_options,
        )

    async def create_task(
        self,
        *,
        body: DealTasksRequest | DealTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, CreateTaskErrorBody]:
        """Create a new task

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dealTasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealTasksRequest | DealTasksRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=create_task_error_mapper,
            request_options=request_options,
        )

    async def delete_a_custom_deal_field_data(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealCustomFieldDataResponseDeleteACustomDealFieldData, DeleteACustomDealFieldDataErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealCustomFieldData/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealCustomFieldDataResponseDeleteACustomDealFieldData],
            error_mapper=delete_a_custom_deal_field_data_error_mapper,
            request_options=request_options,
        )

    async def delete_a_custom_deal_field_meta(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealCustomFieldMetaResponseDeleteACustomDealFieldMeta, DeleteACustomDealFieldMetaErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: ID of the field to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealCustomFieldMeta/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealCustomFieldMetaResponseDeleteACustomDealFieldMeta],
            error_mapper=delete_a_custom_deal_field_meta_error_mapper,
            request_options=request_options,
        )

    async def delete_a_deal(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, DeleteADealErrorBody]:
        """Delete an existing deal

        Args:
            id_: The Deal's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/deals/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=delete_a_deal_error_mapper,
            request_options=request_options,
        )

    async def delete_a_deal_role(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteADealRoleErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: Deal role's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealRoles/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_a_deal_role_error_mapper,
            request_options=request_options,
        )

    async def delete_a_deal_stage(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete an existing stage

        Args:
            id_: Deal stage's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealStages/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_a_deal_task_type(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteADealTaskTypeErrorBody]:
        """Delete an existing task type

        Args:
            id_: Deal task type's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealTasktypes/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_empty_response,
            error_mapper=delete_a_deal_task_type_error_mapper,
            request_options=request_options,
        )

    async def delete_a_pipeline(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, RawError]:
        """Delete an existing pipeline

        Args:
            id_: Pipeline's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealGroups/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_task(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTaskErrorBody]:
        """Delete an existing task

        Args:
            id_: The task id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dealTasks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_task_error_mapper,
            request_options=request_options,
        )

    async def get_task(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealTasksResponseGetTask, GetTaskErrorBody]:
        """Retrieve an existing task

        Args:
            id_: The ID of the task
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealTasks/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealTasksResponseGetTask],
            error_mapper=get_task_error_mapper,
            request_options=request_options,
        )

    async def list_all_custom_fielddata_field_values(
        self, *, filters_deal_id: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealCustomFieldDataResponseListAllCustomFielddataFieldValues, RawError]:
        """Send a ``GET`` request.

        Args:
            filters_deal_id: Filter results by a specific deal (note that Id uses a capital I)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealCustomFieldData"),
            query_params=[param[str | None]("filters[dealId]", filters_deal_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealCustomFieldDataResponseListAllCustomFielddataFieldValues],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_all_deal_activities(
        self,
        *,
        exclude: str | None = None,
        deal: str | None = None,
        filters_data_type: str | None = None,
        filters_data_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, ListAllDealActivitiesErrorBody]:
        """View a recent activity for Deals. A specific deal's activity can also be viewed using
        /api/3/deals/[dealID]/dealActivities.

        Args:
            exclude: Include this param to exclude "email", "connection_email", and "LinkData" activity types
            deal: Filter by deal ID
            filters_data_type: Enter any dataType (see Response Details) to filter by that type. Examples: "userid" or
                task" or "note"
            filters_data_id: Enter any dataId (see Response details) to filter by related object. Example "291" for a
                note with ID 291
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealActivities"),
            query_params=[
                param[str | None]("exclude", exclude),
                param[str | None]("deal", deal),
                param[str | None]("filters[data_type]", filters_data_type),
                param[str | None]("filters[data_id]", filters_data_id),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=list_all_deal_activities_error_mapper,
            request_options=request_options,
        )

    async def list_all_deal_roles(
        self, *, search: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealRolesResponse, ListAllDealRolesErrorBody]:
        """Send a ``GET`` request.

        Args:
            search: (optional string used to search for matching titles)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealRoles"),
            query_params=[param[str | None]("search", search)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealRolesResponse],
            error_mapper=list_all_deal_roles_error_mapper,
            request_options=request_options,
        )

    async def list_all_deal_stages(
        self,
        *,
        filters_title: str | None = None,
        filters_d_groupid: str | None = None,
        orders_title: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealStagesResponseListAllDealStages, ListAllDealStagesErrorBody]:
        """Retrieve all existing stages

        Args:
            filters_title: Filter by deal stages' titles. Any stages whose titles partial-match the filter value are
                returned
            filters_d_groupid: Filter by pipeline's id
            orders_title: Order by deal stage's title
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealStages"),
            query_params=[
                param[str | None]("filters[title]", filters_title),
                param[str | None]("filters[d_groupid]", filters_d_groupid),
                param[str | None]("orders[title]", orders_title),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealStagesResponseListAllDealStages],
            error_mapper=list_all_deal_stages_error_mapper,
            request_options=request_options,
        )

    async def list_all_deal_task_types(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealTasktypesResponseListAllDealTaskTypes, ListAllDealTaskTypesErrorBody]:
        """Retrieve all existing task types

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealTasktypes"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealTasktypesResponseListAllDealTaskTypes],
            error_mapper=list_all_deal_task_types_error_mapper,
            request_options=request_options,
        )

    async def list_all_deals(
        self,
        *,
        filters_search: str | None = None,
        filters_search_field: str | None = None,
        filters_title: str | None = None,
        filters_stage: int | None = None,
        filters_group: int | None = None,
        filters_status: int | None = None,
        filters_owner: int | None = None,
        filters_nextdate_range: str | None = None,
        filters_tag: str | None = None,
        filters_tasktype: str | None = None,
        filters_created_before: Date | None = None,
        filters_created_after: Date | None = None,
        filters_updated_before: Date | None = None,
        filters_updated_after: Date | None = None,
        filters_organization: int | None = None,
        filters_minimum_value: int | None = None,
        filters_maximum_value: int | None = None,
        filters_score_greater_than: str | None = None,
        filters_score_less_than: str | None = None,
        filters_score: str | None = None,
        orders_title: str | None = "ASC",
        orders_value: str | None = "ASC",
        orders_cdate: str | None = "ASC",
        orders_contact_name: str | None = "ASC",
        orders_contact_orgname: str | None = "ASC",
        orders_next_action: str | None = "ASC",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealsResponse, ListAllDealsErrorBody]:
        """Retrieve all existing deals

        Args:
            filters_search: Search text to use with ``search_field`` parameter.
            filters_search_field: Field to search for. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__.
            filters_title: Filter by deal's title
            filters_stage: Filter by deal's stage
            filters_group: Filter by deal's pipeline
            filters_status: Filter by deal's status. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__
            filters_owner: Filter by deal's owner
            filters_nextdate_range: Filter by deal's tasks due dates. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__
            filters_tag: Filter by tag names associated with deal's primary contact. See `available values
                <https://developers.activecampaign.com/reference/deal#deals-parameters-available-values>`__.
            filters_tasktype: Filter by deals that have tasks with given type
            filters_created_before: Returns deals that are created less than given date
            filters_created_after: Returns deals that are created greater than or equal to given date
            filters_updated_before: Returns deals that are updated less than given date
            filters_updated_after: Returns deals that are updated greater than or equal to given date
            filters_organization: Filter by deal's primary contact's organization's id
            filters_minimum_value: In USD with dollar portion. Returns deals whose values are greater than or equal to
                given value
            filters_maximum_value: In USD with dollar portion. Returns deals whose values are less than or equal to
                given value
            filters_score_greater_than: In a format of ``<score_id>:<score_value>``. Returns deals whose score value is
                greater than given value
            filters_score_less_than: In a format of ``<score_id>:<score_value>``. Returns deals whose score value is
                less than given value
            filters_score: In a format of ``<score_id>:<score_value>``. Returns deals whose score value is equal to
                given value
            orders_title: Order by deal's title.
            orders_value: Order by deal's value.
            orders_cdate: Order by deal's created date.
            orders_contact_name: Order by deal's primary contact's first name.
            orders_contact_orgname: Order by deal's primary contact's organization name.
            orders_next_action: Order by deal's next task's due date first. Then append deals with no next task. Lastly
                append deals with overdue tasks. If dates are the same, order by deal's id.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/deals"),
            query_params=[
                param[str | None]("filters[search]", filters_search),
                param[str | None]("filters[search_field]", filters_search_field),
                param[str | None]("filters[title]", filters_title),
                param[int | None]("filters[stage]", filters_stage),
                param[int | None]("filters[group]", filters_group),
                param[int | None]("filters[status]", filters_status),
                param[int | None]("filters[owner]", filters_owner),
                param[str | None]("filters[nextdate_range]", filters_nextdate_range),
                param[str | None]("filters[tag]", filters_tag),
                param[str | None]("filters[tasktype]", filters_tasktype),
                param[Date | None]("filters[created_before]", filters_created_before),
                param[Date | None]("filters[created_after]", filters_created_after),
                param[Date | None]("filters[updated_before]", filters_updated_before),
                param[Date | None]("filters[updated_after]", filters_updated_after),
                param[int | None]("filters[organization]", filters_organization),
                param[int | None]("filters[minimum_value]", filters_minimum_value),
                param[int | None]("filters[maximum_value]", filters_maximum_value),
                param[str | None]("filters[score_greater_than]", filters_score_greater_than),
                param[str | None]("filters[score_less_than]", filters_score_less_than),
                param[str | None]("filters[score]", filters_score),
                param[str | None]("orders[title]", orders_title),
                param[str | None]("orders[value]", orders_value),
                param[str | None]("orders[cdate]", orders_cdate),
                param[str | None]("orders[contact_name]", orders_contact_name),
                param[str | None]("orders[contact_orgname]", orders_contact_orgname),
                param[str | None]("orders[next-action]", orders_next_action),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealsResponse],
            error_mapper=list_all_deals_error_mapper,
            request_options=request_options,
        )

    async def list_all_pipelines(
        self,
        *,
        filters_title: str | None = None,
        filters_have_stages: int | None = None,
        orders_title: str | None = "ASC",
        orders_popular: str | None = "ASC",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealGroupsResponseListAllPipelines, ListAllPipelinesErrorBody]:
        """Retrieve all existing pipelines

        Args:
            filters_title: Filter by pipeline's title. The filter matches any pipeline titles that contain the provided
                title (i.e. "Contact" matches all of "In Contact", "To Contact", and "Contact Pipeline").
            filters_have_stages: Filter by whether pipelines have deal stages. Can be either ``1`` or ``0``. If ``1``,
                only pipelines with at least one stage will be returned.
            orders_title: Order by Pipeline's title
            orders_popular: Order by number of deals each pipeline has. If pipelines have same number of deals,
                pipelines' created dates are used to determine the order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealGroups"),
            query_params=[
                param[str | None]("filters[title]", filters_title),
                param[int | None]("filters[have_stages]", filters_have_stages),
                param[str | None]("orders[title]", orders_title),
                param[str | None]("orders[popular]", orders_popular),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealGroupsResponseListAllPipelines],
            error_mapper=list_all_pipelines_error_mapper,
            request_options=request_options,
        )

    async def list_all_tasks(
        self,
        *,
        filters_title: str | None = None,
        filters_reltype: str | None = None,
        filters_relid: int | None = None,
        filters_status: int | None = None,
        filters_note: str | None = None,
        filters_duedate: Date | None = None,
        filters_d_tasktypeid: int | None = None,
        filters_userid: int | None = None,
        filters_due_after: str | None = None,
        fitlers_due_before: str | None = None,
        filters_duedate_range: str | None = None,
        filters_assignee_userid: int | None = None,
        filters_outcome_id: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealTasksResponse, ListAllTasksErrorBody]:
        """Retrieve a list of existing tasks

        Args:
            filters_title: The title to be assigned to the task
            filters_reltype: The name of the relating object (see relationships table)
            filters_relid: The id of the relational object for this task
            filters_status: Task status means complete or incomplete. 1 is complete and 0 is incomplete.
            filters_note: The content describing the task
            filters_duedate: Due date of the task
            filters_d_tasktypeid: The type of the task based on the available Task Types in the account
            filters_userid: User ID this task belongs to
            filters_due_after: Filter deal tasks that are due after a specific date
            fitlers_due_before: Filter deal tasks that are due before a specific date
            filters_duedate_range: Filter deal tasks that are due between specific date range (YYYY-MM-DD+YYYY-MM-DD
                format) or get categorized tasks (upcoming, scheduled, overdue values)
            filters_assignee_userid: The id of the user a task is assigned to
            filters_outcome_id: The id of a task outcome that the task belongs to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealTasks"),
            query_params=[
                param[str | None]("filters[title]", filters_title),
                param[str | None]("filters[reltype]", filters_reltype),
                param[int | None]("filters[relid]", filters_relid),
                param[int | None]("filters[status]", filters_status),
                param[str | None]("filters[note]", filters_note),
                param[Date | None]("filters[duedate]", filters_duedate),
                param[int | None]("filters[d_tasktypeid]", filters_d_tasktypeid),
                param[int | None]("filters[userid]", filters_userid),
                param[str | None]("filters[due_after]", filters_due_after),
                param[str | None]("Fitlers[due_before]", fitlers_due_before),
                param[str | None]("filters[duedate_range]", filters_duedate_range),
                param[int | None]("filters[assignee_userid]", filters_assignee_userid),
                param[int | None]("filters[outcome_id]", filters_outcome_id),
            ],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealTasksResponse],
            error_mapper=list_all_tasks_error_mapper,
            request_options=request_options,
        )

    async def move_deal_tasks_to_another_deal_task_type(
        self,
        id_: int,
        *,
        body: DealTasktypesDealTasksRequest | DealTasktypesDealTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealTasktypesDealTasksResponse, MoveDealTasksToAnotherDealTaskTypeErrorBody]:
        """Move tasks to a different task type

        Args:
            id_: Deal task type's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/dealTasktypes/{id}/dealTasks"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealTasktypesDealTasksRequest | DealTasktypesDealTasksRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealTasktypesDealTasksResponse],
            error_mapper=move_deal_tasks_to_another_deal_task_type_error_mapper,
            request_options=request_options,
        )

    async def move_deals_to_another_deal_stage(
        self,
        id_: int,
        *,
        body: DealStagesDealsRequest | DealStagesDealsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealStagesDealsResponse, MoveDealsToAnotherDealStageErrorBody]:
        """Move all deals in one stage to another stage

        Args:
            id_: Deal stage's id whose deals are to be moved to another deal stage
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/dealStages/{id}/deals"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealStagesDealsRequest | DealStagesDealsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealStagesDealsResponse],
            error_mapper=move_deals_to_another_deal_stage_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_custom_deal_field_meta(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealCustomFieldMetaResponse, RetrieveACustomDealFieldMetaErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the field to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealCustomFieldMeta/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealCustomFieldMetaResponse],
            error_mapper=retrieve_a_custom_deal_field_meta_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_custom_deal_field_value(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealCustomFieldDataResponse, RetrieveACustomDealFieldValueErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: ID of the dealCustomFieldData to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealCustomFieldData/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealCustomFieldDataResponse],
            error_mapper=retrieve_a_custom_deal_field_value_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_deal(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealsResponseRetrieveADeal, RawError]:
        """Retrieve an existing deal

        Args:
            id_: The Deal's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/deals/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealsResponseRetrieveADeal],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def retrieve_a_deal_stage(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealStagesResponseRetrieveADealStage, RetrieveADealStageErrorBody]:
        """Retrieve an existing stage

        Args:
            id_: Deal stage's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealStages/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealStagesResponseRetrieveADealStage],
            error_mapper=retrieve_a_deal_stage_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_deal_task_type(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealTasktypesResponse, RetrieveADealTaskTypeErrorBody]:
        """Retrieve an existing task type

        Args:
            id_: Deal task type's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealTasktypes/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealTasktypesResponse],
            error_mapper=retrieve_a_deal_task_type_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_pipeline(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealGroupsResponseRetrieveAPipeline, RetrieveAPipelineErrorBody]:
        """Retrieve an existing pipeline

        Args:
            id_: Pipeline's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealGroups/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealGroupsResponseRetrieveAPipeline],
            error_mapper=retrieve_a_pipeline_error_mapper,
            request_options=request_options,
        )

    async def retrieve_all_custom_deal_field_meta(
        self, *, limit: int | None = 100, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta, RawError]:
        """Send a ``GET`` request.

        Args:
            limit: The number of fields returned per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealCustomFieldMeta"),
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def retrieve_inaccessible_pipelines_by_user(
        self, deal_ids: list[int], user_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DealGroupGetInaccessibleDealGroupsResponse, RetrieveInaccessiblePipelinesByUserErrorBody]:
        """Retrieve pipelines that given user doesn't have access to

        Args:
            deal_ids: Deal Ids
            user_id: User's Id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dealGroup/get_inaccessible_deal_groups"),
            query_params=[param[list[int]]("dealIds[]", deal_ids), param[int]("userId", user_id)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealGroupGetInaccessibleDealGroupsResponse],
            error_mapper=retrieve_inaccessible_pipelines_by_user_error_mapper,
            request_options=request_options,
        )

    async def update_a_custom_deal_field_meta(
        self,
        id_: int,
        *,
        body: (
            DealCustomFieldMetaRequestUpdateACustomDealFieldMeta
            | DealCustomFieldMetaRequestUpdateACustomDealFieldMetaDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealCustomFieldMetaResponse, UpdateACustomDealFieldMetaErrorBody]:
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
            url_template=self._server.default("/dealCustomFieldMeta/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DealCustomFieldMetaRequestUpdateACustomDealFieldMeta
                    | DealCustomFieldMetaRequestUpdateACustomDealFieldMetaDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealCustomFieldMetaResponse],
            error_mapper=update_a_custom_deal_field_meta_error_mapper,
            request_options=request_options,
        )

    async def update_a_custom_deal_field_value(
        self,
        id_: int,
        *,
        body: (
            DealCustomFieldDataRequestUpdateACustomDealFieldValue
            | DealCustomFieldDataRequestUpdateACustomDealFieldValueDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealCustomFieldDataResponse, UpdateACustomDealFieldValueErrorBody]:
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
            url_template=self._server.default("/dealCustomFieldData/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DealCustomFieldDataRequestUpdateACustomDealFieldValue
                    | DealCustomFieldDataRequestUpdateACustomDealFieldValueDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealCustomFieldDataResponse],
            error_mapper=update_a_custom_deal_field_value_error_mapper,
            request_options=request_options,
        )

    async def update_a_deal_new(
        self,
        id_: int,
        *,
        body: DealsRequestUpdateADealNew | DealsRequestUpdateADealNewDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, UpdateADealNewErrorBody]:
        """Update an existing deal

        Args:
            id_: The Deal's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/deals/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealsRequestUpdateADealNew | DealsRequestUpdateADealNewDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=update_a_deal_new_error_mapper,
            request_options=request_options,
        )

    async def update_a_deal_note(
        self,
        id_: str,
        note_id: str,
        *,
        body: DealsNotesRequestUpdateADealNote | DealsNotesRequestUpdateADealNoteDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealsNotesResponseUpdateADealNote, RawError]:
        """Update an existing note for a deal

        Args:
            id_: Deal's id to assign new note to
            note_id: Deal note's id to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/deals/{id}/notes/{noteId}"),
            path_params=[param[str]("id", id_), param[str]("noteId", note_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealsNotesRequestUpdateADealNote | DealsNotesRequestUpdateADealNoteDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealsNotesResponseUpdateADealNote],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_a_deal_stage(
        self,
        id_: int,
        *,
        reorder: int | None = None,
        body: DealStagesRequestUpdateADealStage | DealStagesRequestUpdateADealStageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealStagesResponse, UpdateADealStageErrorBody]:
        """Update an existing stage

        Args:
            id_: Deal stage's id
            reorder: Whether to reorder stages within the pipeline after creating a new deal stage. Can be one of ``0``
                and ``1``. If set to ``1``, new order values will be assigned to all stages within the same pipeline. If
                deal stages with the same order exists, the stage with the highest ``id`` will be assigned with the
                lowest ``order``
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/dealStages/{id}"),
            path_params=[param[int]("id", id_)],
            query_params=[param[int | None]("reorder", reorder)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealStagesRequestUpdateADealStage | DealStagesRequestUpdateADealStageDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealStagesResponse],
            error_mapper=update_a_deal_stage_error_mapper,
            request_options=request_options,
        )

    async def update_a_deal_task_type(
        self,
        id_: int,
        *,
        body: DealTasktypesRequestUpdateADealTaskType | DealTasktypesRequestUpdateADealTaskTypeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealTasktypesResponse, UpdateADealTaskTypeErrorBody]:
        """Update an existing task type

        Args:
            id_: Deal task type's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/dealTasktypes/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DealTasktypesRequestUpdateADealTaskType | DealTasktypesRequestUpdateADealTaskTypeDict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealTasktypesResponse],
            error_mapper=update_a_deal_task_type_error_mapper,
            request_options=request_options,
        )

    async def update_a_pipeline(
        self,
        id_: int,
        *,
        body: DealGroupsRequestUpdateAPipeline | DealGroupsRequestUpdateAPipelineDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DealGroupsResponseUpdateAPipeline, UpdateAPipelineErrorBody]:
        """Update an existing pipeline

        Args:
            id_: Pipeline's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/dealGroups/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealGroupsRequestUpdateAPipeline | DealGroupsRequestUpdateAPipelineDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[DealGroupsResponseUpdateAPipeline],
            error_mapper=update_a_pipeline_error_mapper,
            request_options=request_options,
        )

    async def update_task(
        self,
        id_: int,
        *,
        body: DealTasksRequestUpdateTask | DealTasksRequestUpdateTaskDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, UpdateTaskErrorBody]:
        """Update an existing task

        Args:
            id_: The ID of the task
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/dealTasks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DealTasksRequestUpdateTask | DealTasksRequestUpdateTaskDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=update_task_error_mapper,
            request_options=request_options,
        )

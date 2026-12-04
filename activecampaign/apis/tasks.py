from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_a_task_outcome1_error import CreateATaskOutcome1ErrorBody, create_a_task_outcome1_error_mapper
from ..errors.create_a_task_outcome_error import CreateATaskOutcomeErrorBody, create_a_task_outcome_error_mapper
from ..errors.create_a_task_reminder_error import CreateATaskReminderErrorBody, create_a_task_reminder_error_mapper
from ..errors.delete_a_task_outcome_error import DeleteATaskOutcomeErrorBody, delete_a_task_outcome_error_mapper
from ..errors.delete_a_task_type_outcome_relation_error import (
    DeleteATaskTypeOutcomeRelationErrorBody,
    delete_a_task_type_outcome_relation_error_mapper,
)
from ..errors.list_all_task_outcomes_error import ListAllTaskOutcomesErrorBody, list_all_task_outcomes_error_mapper
from ..errors.list_all_task_type_outcome_relations_error import (
    ListAllTaskTypeOutcomeRelationsErrorBody,
    list_all_task_type_outcome_relations_error_mapper,
)
from ..errors.retrieve_a_task_outcome_error import RetrieveATaskOutcomeErrorBody, retrieve_a_task_outcome_error_mapper
from ..errors.retrieve_a_task_type_outcome_relation_error import (
    RetrieveATaskTypeOutcomeRelationErrorBody,
    retrieve_a_task_type_outcome_relation_error_mapper,
)
from ..errors.update_a_task_outcome1_error import UpdateATaskOutcome1ErrorBody, update_a_task_outcome1_error_mapper
from ..errors.update_a_task_outcome_error import UpdateATaskOutcomeErrorBody, update_a_task_outcome_error_mapper
from ..models.enums.filters_sentiment import FiltersSentimentOrStr
from ..models.task_notifications_request import TaskNotificationsRequest, TaskNotificationsRequestDict
from ..models.task_outccomes_request import TaskOutccomesRequest, TaskOutccomesRequestDict
from ..models.task_outccomes_response import TaskOutccomesResponse
from ..models.task_outcomes_request import TaskOutcomesRequest, TaskOutcomesRequestDict
from ..models.task_outcomes_response import TaskOutcomesResponse
from ..models.task_outcomes_response_list_all_task_outcomes import TaskOutcomesResponseListAllTaskOutcomes
from ..models.task_outcomes_response_retrieve_a_task_outcome import TaskOutcomesResponseRetrieveATaskOutcome
from ..models.tasktype_outcome_rels_request import TasktypeOutcomeRelsRequest, TasktypeOutcomeRelsRequestDict
from ..models.tasktype_outcome_rels_request_update_a_task_outcome1 import (
    TasktypeOutcomeRelsRequestUpdateATaskOutcome1,
    TasktypeOutcomeRelsRequestUpdateATaskOutcome1Dict,
)
from ..models.tasktype_outcome_rels_response import TasktypeOutcomeRelsResponse
from ..models.tasktype_outcome_rels_response_list_all_task_type_outcome_relations import (
    TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations,
)
from ..models.tasktype_outcome_rels_response_retrieve_a_task_type_outcome_relation import (
    TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation,
)
from ..models.tasktype_outcome_rels_response_update_a_task_outcome1 import (
    TasktypeOutcomeRelsResponseUpdateATaskOutcome1,
)
from ..server.server import Server


class Tasks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TasksWithRawResponse(client, server, auth)

    def create_a_task_outcome(
        self,
        *,
        body: TaskOutcomesRequest | TaskOutcomesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TaskOutcomesResponse:
        """Create a new task outcome

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``TaskOutcomes422ErrorCreateATaskOutcome | RawError``."""
        return unwrap(self._with_raw_response.create_a_task_outcome(body=body, request_options=request_options))

    def create_a_task_outcome_1(
        self,
        *,
        body: TasktypeOutcomeRelsRequest | TasktypeOutcomeRelsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TasktypeOutcomeRelsResponse:
        """Create a new task type

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 422 ``error`` is ``dict[str, Any] | TasktypeOutcomeRels422ErrorCreateATaskOutcome1 |
                RawError``."""
        return unwrap(self._with_raw_response.create_a_task_outcome_1(body=body, request_options=request_options))

    def create_a_task_reminder(
        self,
        *,
        body: TaskNotificationsRequest | TaskNotificationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Create a new task reminder

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``Any | RawError``."""
        return unwrap(self._with_raw_response.create_a_task_reminder(body=body, request_options=request_options))

    def delete_a_task_outcome(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete an existing task outcome

        Args:
            id_: Task outcome's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``TaskOutccomes404ErrorDeleteATaskOutcome | RawError``."""
        return unwrap(self._with_raw_response.delete_a_task_outcome(id_, request_options=request_options))

    def delete_a_task_type_outcome_relation(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing task type - outcome relation

        Args:
            id_: Task type - outcome relation's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``TasktypeOutcomeRels404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_task_type_outcome_relation(id_, request_options=request_options))

    def list_all_task_outcomes(
        self,
        *,
        filters_sentiment: FiltersSentimentOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TaskOutcomesResponseListAllTaskOutcomes:
        """Retrieve all existing task outcomes

        Args:
            filters_sentiment: 1 is for Negative, 2 is for Neutral and 3 is for Positive
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_all_task_outcomes(
                filters_sentiment=filters_sentiment, request_options=request_options
            ),
        )

    def list_all_task_type_outcome_relations(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations:
        """Retrieve all existing task type - outcome relations

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.list_all_task_type_outcome_relations(request_options=request_options))

    def retrieve_a_task_outcome(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> TaskOutcomesResponseRetrieveATaskOutcome:
        """Retrieve an existing task outcome

        Args:
            id_: Task outcome's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``TaskOutcomes404ErrorRetrieveATaskOutcome | RawError``."""
        return unwrap(self._with_raw_response.retrieve_a_task_outcome(id_, request_options=request_options))

    def retrieve_a_task_type_outcome_relation(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation:
        """Retrieve an existing task type - outcome relation

        Args:
            id_: Task type - outcome relation's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``TasktypeOutcomeRels404ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.retrieve_a_task_type_outcome_relation(id_, request_options=request_options)
        )

    def update_a_task_outcome(
        self,
        id_: int,
        *,
        body: TaskOutccomesRequest | TaskOutccomesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TaskOutccomesResponse:
        """Update an existing task outcome

        Args:
            id_: Task outcome's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``TaskOutccomes422ErrorUpdateATaskOutcome | RawError``."""
        return unwrap(self._with_raw_response.update_a_task_outcome(id_, body=body, request_options=request_options))

    def update_a_task_outcome_1(
        self,
        id_: int,
        *,
        body: (
            TasktypeOutcomeRelsRequestUpdateATaskOutcome1 | TasktypeOutcomeRelsRequestUpdateATaskOutcome1Dict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TasktypeOutcomeRelsResponseUpdateATaskOutcome1:
        """Update an existing task type

        Args:
            id_: Task type - outcome relation's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 422 ``error`` is ``dict[str, Any] | TasktypeOutcomeRelsResponseUpdateATaskOutcome1OneOf |
                RawError``."""
        return unwrap(self._with_raw_response.update_a_task_outcome_1(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> TasksWithRawResponse:
        return self._with_raw_response


class AsyncTasks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTasksWithRawResponse(client, server, auth)

    async def create_a_task_outcome(
        self,
        *,
        body: TaskOutcomesRequest | TaskOutcomesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TaskOutcomesResponse:
        """Create a new task outcome

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``TaskOutcomes422ErrorCreateATaskOutcome | RawError``."""
        return unwrap(await self._with_raw_response.create_a_task_outcome(body=body, request_options=request_options))

    async def create_a_task_outcome_1(
        self,
        *,
        body: TasktypeOutcomeRelsRequest | TasktypeOutcomeRelsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TasktypeOutcomeRelsResponse:
        """Create a new task type

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 422 ``error`` is ``dict[str, Any] | TasktypeOutcomeRels422ErrorCreateATaskOutcome1 |
                RawError``."""
        return unwrap(await self._with_raw_response.create_a_task_outcome_1(body=body, request_options=request_options))

    async def create_a_task_reminder(
        self,
        *,
        body: TaskNotificationsRequest | TaskNotificationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Create a new task reminder

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``Any | RawError``."""
        return unwrap(await self._with_raw_response.create_a_task_reminder(body=body, request_options=request_options))

    async def delete_a_task_outcome(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing task outcome

        Args:
            id_: Task outcome's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``TaskOutccomes404ErrorDeleteATaskOutcome | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_task_outcome(id_, request_options=request_options))

    async def delete_a_task_type_outcome_relation(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing task type - outcome relation

        Args:
            id_: Task type - outcome relation's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``TasktypeOutcomeRels404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_a_task_type_outcome_relation(id_, request_options=request_options)
        )

    async def list_all_task_outcomes(
        self,
        *,
        filters_sentiment: FiltersSentimentOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TaskOutcomesResponseListAllTaskOutcomes:
        """Retrieve all existing task outcomes

        Args:
            filters_sentiment: 1 is for Negative, 2 is for Neutral and 3 is for Positive
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_task_outcomes(
                filters_sentiment=filters_sentiment, request_options=request_options
            ),
        )

    async def list_all_task_type_outcome_relations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations:
        """Retrieve all existing task type - outcome relations

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_all_task_type_outcome_relations(request_options=request_options)
        )

    async def retrieve_a_task_outcome(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TaskOutcomesResponseRetrieveATaskOutcome:
        """Retrieve an existing task outcome

        Args:
            id_: Task outcome's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``TaskOutcomes404ErrorRetrieveATaskOutcome | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_a_task_outcome(id_, request_options=request_options))

    async def retrieve_a_task_type_outcome_relation(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation:
        """Retrieve an existing task type - outcome relation

        Args:
            id_: Task type - outcome relation's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``TasktypeOutcomeRels404ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_a_task_type_outcome_relation(id_, request_options=request_options)
        )

    async def update_a_task_outcome(
        self,
        id_: int,
        *,
        body: TaskOutccomesRequest | TaskOutccomesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TaskOutccomesResponse:
        """Update an existing task outcome

        Args:
            id_: Task outcome's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 422 ``error`` is ``TaskOutccomes422ErrorUpdateATaskOutcome | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_task_outcome(id_, body=body, request_options=request_options)
        )

    async def update_a_task_outcome_1(
        self,
        id_: int,
        *,
        body: (
            TasktypeOutcomeRelsRequestUpdateATaskOutcome1 | TasktypeOutcomeRelsRequestUpdateATaskOutcome1Dict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TasktypeOutcomeRelsResponseUpdateATaskOutcome1:
        """Update an existing task type

        Args:
            id_: Task type - outcome relation's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 422 ``error`` is ``dict[str, Any] | TasktypeOutcomeRelsResponseUpdateATaskOutcome1OneOf |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_task_outcome_1(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTasksWithRawResponse:
        return self._with_raw_response


class TasksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_a_task_outcome(
        self,
        *,
        body: TaskOutcomesRequest | TaskOutcomesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TaskOutcomesResponse, CreateATaskOutcomeErrorBody]:
        """Create a new task outcome

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/taskOutcomes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TaskOutcomesRequest | TaskOutcomesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TaskOutcomesResponse],
            error_mapper=create_a_task_outcome_error_mapper,
            request_options=request_options,
        )

    def create_a_task_outcome_1(
        self,
        *,
        body: TasktypeOutcomeRelsRequest | TasktypeOutcomeRelsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TasktypeOutcomeRelsResponse, CreateATaskOutcome1ErrorBody]:
        """Create a new task type

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tasktypeOutcomeRels"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TasktypeOutcomeRelsRequest | TasktypeOutcomeRelsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TasktypeOutcomeRelsResponse],
            error_mapper=create_a_task_outcome1_error_mapper,
            request_options=request_options,
        )

    def create_a_task_reminder(
        self,
        *,
        body: TaskNotificationsRequest | TaskNotificationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, CreateATaskReminderErrorBody]:
        """Create a new task reminder

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/taskNotifications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TaskNotificationsRequest | TaskNotificationsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[Any],
            error_mapper=create_a_task_reminder_error_mapper,
            request_options=request_options,
        )

    def delete_a_task_outcome(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteATaskOutcomeErrorBody]:
        """Delete an existing task outcome

        Args:
            id_: Task outcome's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/taskOutccomes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_a_task_outcome_error_mapper,
            request_options=request_options,
        )

    def delete_a_task_type_outcome_relation(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteATaskTypeOutcomeRelationErrorBody]:
        """Delete an existing task type - outcome relation

        Args:
            id_: Task type - outcome relation's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tasktypeOutcomeRels/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_a_task_type_outcome_relation_error_mapper,
            request_options=request_options,
        )

    def list_all_task_outcomes(
        self,
        *,
        filters_sentiment: FiltersSentimentOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TaskOutcomesResponseListAllTaskOutcomes, ListAllTaskOutcomesErrorBody]:
        """Retrieve all existing task outcomes

        Args:
            filters_sentiment: 1 is for Negative, 2 is for Neutral and 3 is for Positive
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/taskOutcomes"),
            query_params=[param[FiltersSentimentOrStr | None]("filters[sentiment]", filters_sentiment)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TaskOutcomesResponseListAllTaskOutcomes],
            error_mapper=list_all_task_outcomes_error_mapper,
            request_options=request_options,
        )

    def list_all_task_type_outcome_relations(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations, ListAllTaskTypeOutcomeRelationsErrorBody
    ]:
        """Retrieve all existing task type - outcome relations

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tasktypeOutcomeRels"),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations],
            error_mapper=list_all_task_type_outcome_relations_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_task_outcome(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TaskOutcomesResponseRetrieveATaskOutcome, RetrieveATaskOutcomeErrorBody]:
        """Retrieve an existing task outcome

        Args:
            id_: Task outcome's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/taskOutcomes/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TaskOutcomesResponseRetrieveATaskOutcome],
            error_mapper=retrieve_a_task_outcome_error_mapper,
            request_options=request_options,
        )

    def retrieve_a_task_type_outcome_relation(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation, RetrieveATaskTypeOutcomeRelationErrorBody
    ]:
        """Retrieve an existing task type - outcome relation

        Args:
            id_: Task type - outcome relation's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tasktypeOutcomeRels/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation],
            error_mapper=retrieve_a_task_type_outcome_relation_error_mapper,
            request_options=request_options,
        )

    def update_a_task_outcome(
        self,
        id_: int,
        *,
        body: TaskOutccomesRequest | TaskOutccomesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TaskOutccomesResponse, UpdateATaskOutcomeErrorBody]:
        """Update an existing task outcome

        Args:
            id_: Task outcome's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/taskOutccomes/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TaskOutccomesRequest | TaskOutccomesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TaskOutccomesResponse],
            error_mapper=update_a_task_outcome_error_mapper,
            request_options=request_options,
        )

    def update_a_task_outcome_1(
        self,
        id_: int,
        *,
        body: (
            TasktypeOutcomeRelsRequestUpdateATaskOutcome1 | TasktypeOutcomeRelsRequestUpdateATaskOutcome1Dict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TasktypeOutcomeRelsResponseUpdateATaskOutcome1, UpdateATaskOutcome1ErrorBody]:
        """Update an existing task type

        Args:
            id_: Task type - outcome relation's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/tasktypeOutcomeRels/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                TasktypeOutcomeRelsRequestUpdateATaskOutcome1 | TasktypeOutcomeRelsRequestUpdateATaskOutcome1Dict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=json_decoder[TasktypeOutcomeRelsResponseUpdateATaskOutcome1],
            error_mapper=update_a_task_outcome1_error_mapper,
            request_options=request_options,
        )


class AsyncTasksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_a_task_outcome(
        self,
        *,
        body: TaskOutcomesRequest | TaskOutcomesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TaskOutcomesResponse, CreateATaskOutcomeErrorBody]:
        """Create a new task outcome

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/taskOutcomes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TaskOutcomesRequest | TaskOutcomesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TaskOutcomesResponse],
            error_mapper=create_a_task_outcome_error_mapper,
            request_options=request_options,
        )

    async def create_a_task_outcome_1(
        self,
        *,
        body: TasktypeOutcomeRelsRequest | TasktypeOutcomeRelsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TasktypeOutcomeRelsResponse, CreateATaskOutcome1ErrorBody]:
        """Create a new task type

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tasktypeOutcomeRels"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TasktypeOutcomeRelsRequest | TasktypeOutcomeRelsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TasktypeOutcomeRelsResponse],
            error_mapper=create_a_task_outcome1_error_mapper,
            request_options=request_options,
        )

    async def create_a_task_reminder(
        self,
        *,
        body: TaskNotificationsRequest | TaskNotificationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, CreateATaskReminderErrorBody]:
        """Create a new task reminder

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/taskNotifications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TaskNotificationsRequest | TaskNotificationsRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[Any],
            error_mapper=create_a_task_reminder_error_mapper,
            request_options=request_options,
        )

    async def delete_a_task_outcome(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteATaskOutcomeErrorBody]:
        """Delete an existing task outcome

        Args:
            id_: Task outcome's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/taskOutccomes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_a_task_outcome_error_mapper,
            request_options=request_options,
        )

    async def delete_a_task_type_outcome_relation(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteATaskTypeOutcomeRelationErrorBody]:
        """Delete an existing task type - outcome relation

        Args:
            id_: Task type - outcome relation's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tasktypeOutcomeRels/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_a_task_type_outcome_relation_error_mapper,
            request_options=request_options,
        )

    async def list_all_task_outcomes(
        self,
        *,
        filters_sentiment: FiltersSentimentOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TaskOutcomesResponseListAllTaskOutcomes, ListAllTaskOutcomesErrorBody]:
        """Retrieve all existing task outcomes

        Args:
            filters_sentiment: 1 is for Negative, 2 is for Neutral and 3 is for Positive
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/taskOutcomes"),
            query_params=[param[FiltersSentimentOrStr | None]("filters[sentiment]", filters_sentiment)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TaskOutcomesResponseListAllTaskOutcomes],
            error_mapper=list_all_task_outcomes_error_mapper,
            request_options=request_options,
        )

    async def list_all_task_type_outcome_relations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations, ListAllTaskTypeOutcomeRelationsErrorBody
    ]:
        """Retrieve all existing task type - outcome relations

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tasktypeOutcomeRels"),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations],
            error_mapper=list_all_task_type_outcome_relations_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_task_outcome(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TaskOutcomesResponseRetrieveATaskOutcome, RetrieveATaskOutcomeErrorBody]:
        """Retrieve an existing task outcome

        Args:
            id_: Task outcome's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/taskOutcomes/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TaskOutcomesResponseRetrieveATaskOutcome],
            error_mapper=retrieve_a_task_outcome_error_mapper,
            request_options=request_options,
        )

    async def retrieve_a_task_type_outcome_relation(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation, RetrieveATaskTypeOutcomeRelationErrorBody
    ]:
        """Retrieve an existing task type - outcome relation

        Args:
            id_: Task type - outcome relation's id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tasktypeOutcomeRels/{id}"),
            path_params=[param[int]("id", id_)],
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation],
            error_mapper=retrieve_a_task_type_outcome_relation_error_mapper,
            request_options=request_options,
        )

    async def update_a_task_outcome(
        self,
        id_: int,
        *,
        body: TaskOutccomesRequest | TaskOutccomesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TaskOutccomesResponse, UpdateATaskOutcomeErrorBody]:
        """Update an existing task outcome

        Args:
            id_: Task outcome's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/taskOutccomes/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TaskOutccomesRequest | TaskOutccomesRequestDict | None](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TaskOutccomesResponse],
            error_mapper=update_a_task_outcome_error_mapper,
            request_options=request_options,
        )

    async def update_a_task_outcome_1(
        self,
        id_: int,
        *,
        body: (
            TasktypeOutcomeRelsRequestUpdateATaskOutcome1 | TasktypeOutcomeRelsRequestUpdateATaskOutcome1Dict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TasktypeOutcomeRelsResponseUpdateATaskOutcome1, UpdateATaskOutcome1ErrorBody]:
        """Update an existing task type

        Args:
            id_: Task type - outcome relation's id
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/tasktypeOutcomeRels/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                TasktypeOutcomeRelsRequestUpdateATaskOutcome1 | TasktypeOutcomeRelsRequestUpdateATaskOutcome1Dict | None
            ](body),
            auth_scheme=self._auth.api_token,
            decoder=async_json_decoder[TasktypeOutcomeRelsResponseUpdateATaskOutcome1],
            error_mapper=update_a_task_outcome1_error_mapper,
            request_options=request_options,
        )

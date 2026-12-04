<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tasks — operations

Accessor: `client.tasks` · Source: `activecampaign/apis/tasks.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tasks.create_a_task_outcome

- **Route**: `POST /taskOutcomes`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_task_outcome(*, body: TaskOutcomesRequest | TaskOutcomesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TaskOutcomesResponse`
- **Returns (raw)**: `ApiResult[TaskOutcomesResponse, CreateATaskOutcomeErrorBody]`
- **Error**: `CreateATaskOutcomeErrorBody` — **Case A (typed)**
- **Error arms**: `TaskOutcomes422ErrorCreateATaskOutcome` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TaskOutcomesRequest` | `activecampaign/models/task_outcomes_request.py` |
| `TaskOutcomesRequestDict` | `activecampaign/models/task_outcomes_request.py` |
| `TaskOutcomesResponse` | `activecampaign/models/task_outcomes_response.py` |
| `CreateATaskOutcomeErrorBody` | `activecampaign/errors/create_a_task_outcome_error.py` |
| `TaskOutcomes422ErrorCreateATaskOutcome` | `activecampaign/models/task_outcomes422_error_create_a_task_outcome.py` |

### client.tasks.create_a_task_outcome_1

- **Route**: `POST /tasktypeOutcomeRels`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_task_outcome_1(*, body: TasktypeOutcomeRelsRequest | TasktypeOutcomeRelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TasktypeOutcomeRelsResponse`
- **Returns (raw)**: `ApiResult[TasktypeOutcomeRelsResponse, CreateATaskOutcome1ErrorBody]`
- **Error**: `CreateATaskOutcome1ErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `TasktypeOutcomeRels422ErrorCreateATaskOutcome1` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TasktypeOutcomeRelsRequest` | `activecampaign/models/tasktype_outcome_rels_request.py` |
| `TasktypeOutcomeRelsRequestDict` | `activecampaign/models/tasktype_outcome_rels_request.py` |
| `TasktypeOutcomeRelsResponse` | `activecampaign/models/tasktype_outcome_rels_response.py` |
| `CreateATaskOutcome1ErrorBody` | `activecampaign/errors/create_a_task_outcome1_error.py` |
| `TasktypeOutcomeRels422ErrorCreateATaskOutcome1` | `activecampaign/models/tasktype_outcome_rels422_error_create_a_task_outcome1.py` |

### client.tasks.create_a_task_reminder

- **Route**: `POST /taskNotifications`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def create_a_task_reminder(*, body: TaskNotificationsRequest | TaskNotificationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, CreateATaskReminderErrorBody]`
- **Error**: `CreateATaskReminderErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TaskNotificationsRequest` | `activecampaign/models/task_notifications_request.py` |
| `TaskNotificationsRequestDict` | `activecampaign/models/task_notifications_request.py` |
| `CreateATaskReminderErrorBody` | `activecampaign/errors/create_a_task_reminder_error.py` |

### client.tasks.delete_a_task_outcome

- **Route**: `DELETE /taskOutccomes/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_task_outcome(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteATaskOutcomeErrorBody]`
- **Error**: `DeleteATaskOutcomeErrorBody` — **Case A (typed)**
- **Error arms**: `TaskOutccomes404ErrorDeleteATaskOutcome` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteATaskOutcomeErrorBody` | `activecampaign/errors/delete_a_task_outcome_error.py` |
| `TaskOutccomes404ErrorDeleteATaskOutcome` | `activecampaign/models/task_outccomes404_error_delete_a_task_outcome.py` |

### client.tasks.delete_a_task_type_outcome_relation

- **Route**: `DELETE /tasktypeOutcomeRels/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def delete_a_task_type_outcome_relation(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteATaskTypeOutcomeRelationErrorBody]`
- **Error**: `DeleteATaskTypeOutcomeRelationErrorBody` — **Case A (typed)**
- **Error arms**: `TasktypeOutcomeRels404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteATaskTypeOutcomeRelationErrorBody` | `activecampaign/errors/delete_a_task_type_outcome_relation_error.py` |
| `TasktypeOutcomeRels404ErrorModel` | `activecampaign/models/tasktype_outcome_rels404_error_model.py` |

### client.tasks.list_all_task_outcomes

- **Route**: `GET /taskOutcomes`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_task_outcomes(*, filters_sentiment: FiltersSentimentOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filters_sentiment` — query `filters[sentiment]`
- **Returns (parsed)**: `TaskOutcomesResponseListAllTaskOutcomes`
- **Returns (raw)**: `ApiResult[TaskOutcomesResponseListAllTaskOutcomes, ListAllTaskOutcomesErrorBody]`
- **Error**: `ListAllTaskOutcomesErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FiltersSentimentOrStr` | `activecampaign/models/enums/filters_sentiment.py` |
| `TaskOutcomesResponseListAllTaskOutcomes` | `activecampaign/models/task_outcomes_response_list_all_task_outcomes.py` |
| `ListAllTaskOutcomesErrorBody` | `activecampaign/errors/list_all_task_outcomes_error.py` |

### client.tasks.list_all_task_type_outcome_relations

- **Route**: `GET /tasktypeOutcomeRels`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def list_all_task_type_outcome_relations(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations`
- **Returns (raw)**: `ApiResult[TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations, ListAllTaskTypeOutcomeRelationsErrorBody]`
- **Error**: `ListAllTaskTypeOutcomeRelationsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TasktypeOutcomeRelsResponseListAllTaskTypeOutcomeRelations` | `activecampaign/models/tasktype_outcome_rels_response_list_all_task_type_outcome_relations.py` |
| `ListAllTaskTypeOutcomeRelationsErrorBody` | `activecampaign/errors/list_all_task_type_outcome_relations_error.py` |

### client.tasks.retrieve_a_task_outcome

- **Route**: `GET /taskOutcomes/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_task_outcome(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `TaskOutcomesResponseRetrieveATaskOutcome`
- **Returns (raw)**: `ApiResult[TaskOutcomesResponseRetrieveATaskOutcome, RetrieveATaskOutcomeErrorBody]`
- **Error**: `RetrieveATaskOutcomeErrorBody` — **Case A (typed)**
- **Error arms**: `TaskOutcomes404ErrorRetrieveATaskOutcome` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TaskOutcomesResponseRetrieveATaskOutcome` | `activecampaign/models/task_outcomes_response_retrieve_a_task_outcome.py` |
| `RetrieveATaskOutcomeErrorBody` | `activecampaign/errors/retrieve_a_task_outcome_error.py` |
| `TaskOutcomes404ErrorRetrieveATaskOutcome` | `activecampaign/models/task_outcomes404_error_retrieve_a_task_outcome.py` |

### client.tasks.retrieve_a_task_type_outcome_relation

- **Route**: `GET /tasktypeOutcomeRels/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def retrieve_a_task_type_outcome_relation(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation`
- **Returns (raw)**: `ApiResult[TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation, RetrieveATaskTypeOutcomeRelationErrorBody]`
- **Error**: `RetrieveATaskTypeOutcomeRelationErrorBody` — **Case A (typed)**
- **Error arms**: `TasktypeOutcomeRels404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation` | `activecampaign/models/tasktype_outcome_rels_response_retrieve_a_task_type_outcome_relation.py` |
| `RetrieveATaskTypeOutcomeRelationErrorBody` | `activecampaign/errors/retrieve_a_task_type_outcome_relation_error.py` |
| `TasktypeOutcomeRels404ErrorModel` | `activecampaign/models/tasktype_outcome_rels404_error_model.py` |

### client.tasks.update_a_task_outcome

- **Route**: `PUT /taskOutccomes/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_task_outcome(id_: int, *, body: TaskOutccomesRequest | TaskOutccomesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `TaskOutccomesResponse`
- **Returns (raw)**: `ApiResult[TaskOutccomesResponse, UpdateATaskOutcomeErrorBody]`
- **Error**: `UpdateATaskOutcomeErrorBody` — **Case A (typed)**
- **Error arms**: `TaskOutccomes422ErrorUpdateATaskOutcome` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TaskOutccomesRequest` | `activecampaign/models/task_outccomes_request.py` |
| `TaskOutccomesRequestDict` | `activecampaign/models/task_outccomes_request.py` |
| `TaskOutccomesResponse` | `activecampaign/models/task_outccomes_response.py` |
| `UpdateATaskOutcomeErrorBody` | `activecampaign/errors/update_a_task_outcome_error.py` |
| `TaskOutccomes422ErrorUpdateATaskOutcome` | `activecampaign/models/task_outccomes422_error_update_a_task_outcome.py` |

### client.tasks.update_a_task_outcome_1

- **Route**: `PUT /tasktypeOutcomeRels/{id}`
- **Auth**: `api_token`
- **Server**: `default`
- **Signature**: `def update_a_task_outcome_1(id_: int, *, body: TasktypeOutcomeRelsRequestUpdateATaskOutcome1 | TasktypeOutcomeRelsRequestUpdateATaskOutcome1Dict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `TasktypeOutcomeRelsResponseUpdateATaskOutcome1`
- **Returns (raw)**: `ApiResult[TasktypeOutcomeRelsResponseUpdateATaskOutcome1, UpdateATaskOutcome1ErrorBody]`
- **Error**: `UpdateATaskOutcome1ErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `TasktypeOutcomeRelsResponseUpdateATaskOutcome1OneOf` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TasktypeOutcomeRelsRequestUpdateATaskOutcome1` | `activecampaign/models/tasktype_outcome_rels_request_update_a_task_outcome1.py` |
| `TasktypeOutcomeRelsRequestUpdateATaskOutcome1Dict` | `activecampaign/models/tasktype_outcome_rels_request_update_a_task_outcome1.py` |
| `TasktypeOutcomeRelsResponseUpdateATaskOutcome1` | `activecampaign/models/tasktype_outcome_rels_response_update_a_task_outcome1.py` |
| `UpdateATaskOutcome1ErrorBody` | `activecampaign/errors/update_a_task_outcome1_error.py` |
| `TasktypeOutcomeRelsResponseUpdateATaskOutcome1OneOf` | `activecampaign/models/unions/tasktype_outcome_rels_response_update_a_task_outcome1_one_of.py` |


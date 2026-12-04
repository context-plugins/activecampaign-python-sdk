from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_outcome_task_outcomes_response import TaskOutcomeTaskOutcomesResponse, TaskOutcomeTaskOutcomesResponseDict


class TaskOutcomesResponseRetrieveATaskOutcome(SdkBaseModel):
    task_outcome: Optional[TaskOutcomeTaskOutcomesResponse] = Field(default=UNSET, alias="taskOutcome")


class TaskOutcomesResponseRetrieveATaskOutcomeDict(TypedDict):
    task_outcome: NotRequired[TaskOutcomeTaskOutcomesResponseDict]

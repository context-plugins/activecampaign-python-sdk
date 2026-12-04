from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_outcome_with_updated_by import TaskOutcomeWithUpdatedBy, TaskOutcomeWithUpdatedByDict


class TaskOutccomesResponse(SdkBaseModel):
    task_outcome: Optional[TaskOutcomeWithUpdatedBy] = Field(default=UNSET, alias="taskOutcome")


class TaskOutccomesResponseDict(TypedDict):
    task_outcome: NotRequired[TaskOutcomeWithUpdatedByDict]

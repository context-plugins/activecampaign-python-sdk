from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_outcome_with_updated_by import TaskOutcomeWithUpdatedBy, TaskOutcomeWithUpdatedByDict


class TasktypeOutcomeRelsResponseUpdateATaskOutcome1(SdkBaseModel):
    task_outcome: Optional[TaskOutcomeWithUpdatedBy] = Field(default=UNSET, alias="taskOutcome")


class TasktypeOutcomeRelsResponseUpdateATaskOutcome1Dict(TypedDict):
    task_outcome: NotRequired[TaskOutcomeWithUpdatedByDict]

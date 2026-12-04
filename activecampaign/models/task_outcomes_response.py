from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_outcome import TaskOutcome, TaskOutcomeDict


class TaskOutcomesResponse(SdkBaseModel):
    task_outcome: Optional[TaskOutcome] = Field(default=UNSET, alias="taskOutcome")


class TaskOutcomesResponseDict(TypedDict):
    task_outcome: NotRequired[TaskOutcomeDict]

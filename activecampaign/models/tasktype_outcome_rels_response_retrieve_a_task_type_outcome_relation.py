from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tasktype_outcome_rel import TasktypeOutcomeRel, TasktypeOutcomeRelDict


class TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelation(SdkBaseModel):
    tasktype_outcome_rel: Optional[TasktypeOutcomeRel] = Field(default=UNSET, alias="tasktypeOutcomeRel")


class TasktypeOutcomeRelsResponseRetrieveATaskTypeOutcomeRelationDict(TypedDict):
    tasktype_outcome_rel: NotRequired[TasktypeOutcomeRelDict]

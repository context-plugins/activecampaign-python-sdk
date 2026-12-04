from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3TasksApi(SdkBaseModel):
    tasktype_outcome_rels: Optional[str] = Field(default=UNSET, alias="tasktypeOutcomeRels")
    deal_tasks: Optional[str] = Field(default=UNSET, alias="dealTasks")


class LinksActiveCampaignApiV3TasksApiDict(TypedDict):
    tasktype_outcome_rels: NotRequired[str]
    deal_tasks: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_task_deal_tasks_request import DealTaskDealTasksRequest, DealTaskDealTasksRequestDict


class DealTasksRequestUpdateTask(SdkBaseModel):
    deal_task: Optional[DealTaskDealTasksRequest] = Field(default=UNSET, alias="dealTask")


class DealTasksRequestUpdateTaskDict(TypedDict):
    deal_task: NotRequired[DealTaskDealTasksRequestDict]

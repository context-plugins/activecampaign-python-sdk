from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_task_deal_tasktypes_deal_tasks_request import (
    DealTaskDealTasktypesDealTasksRequest,
    DealTaskDealTasktypesDealTasksRequestDict,
)


class DealTasktypesDealTasksRequest(SdkBaseModel):
    deal_task: Optional[DealTaskDealTasktypesDealTasksRequest] = Field(default=UNSET, alias="dealTask")


class DealTasktypesDealTasksRequestDict(TypedDict):
    deal_task: NotRequired[DealTaskDealTasktypesDealTasksRequestDict]

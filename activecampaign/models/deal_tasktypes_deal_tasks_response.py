from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_deal_tasktypes_deal_tasks_response import (
    DealDealTasktypesDealTasksResponse,
    DealDealTasktypesDealTasksResponseDict,
)
from .deal_task_deal_tasktypes_deal_tasks_response import (
    DealTaskDealTasktypesDealTasksResponse,
    DealTaskDealTasktypesDealTasksResponseDict,
)


class DealTasktypesDealTasksResponse(SdkBaseModel):
    deal_tasks: Optional[list[DealTaskDealTasktypesDealTasksResponse]] = Field(default=UNSET, alias="dealTasks")
    deals: Optional[list[DealDealTasktypesDealTasksResponse]] = UNSET


class DealTasktypesDealTasksResponseDict(TypedDict):
    deal_tasks: NotRequired[list[DealTaskDealTasktypesDealTasksResponseDict]]
    deals: NotRequired[list[DealDealTasktypesDealTasksResponseDict]]

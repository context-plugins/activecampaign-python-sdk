from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_task_deal_tasks_response_get_task import (
    DealTaskDealTasksResponseGetTask,
    DealTaskDealTasksResponseGetTaskDict,
)


class DealTasksResponseGetTask(SdkBaseModel):
    deal_task: Optional[DealTaskDealTasksResponseGetTask] = Field(default=UNSET, alias="dealTask")


class DealTasksResponseGetTaskDict(TypedDict):
    deal_task: NotRequired[DealTaskDealTasksResponseGetTaskDict]

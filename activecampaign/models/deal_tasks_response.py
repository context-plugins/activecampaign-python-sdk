from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_task_deal_tasks_response import DealTaskDealTasksResponse, DealTaskDealTasksResponseDict
from .meta_without_currencies import MetaWithoutCurrencies, MetaWithoutCurrenciesDict


class DealTasksResponse(SdkBaseModel):
    deal_tasks: Optional[list[DealTaskDealTasksResponse]] = Field(default=UNSET, alias="dealTasks")
    meta: Optional[MetaWithoutCurrencies] = UNSET


class DealTasksResponseDict(TypedDict):
    deal_tasks: NotRequired[list[DealTaskDealTasksResponseDict]]
    meta: NotRequired[MetaWithoutCurrenciesDict]

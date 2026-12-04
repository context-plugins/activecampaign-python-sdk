from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal_task_deal_tasktypes_deal_tasks_response import (
    LinksDealTaskDealTasktypesDealTasksResponse,
    LinksDealTaskDealTasktypesDealTasksResponseDict,
)
from .owner import Owner, OwnerDict


class DealTaskDealTasktypesDealTasksResponse(SdkBaseModel):
    automation: Optional[Any] = UNSET
    cdate: Optional[str] = UNSET
    deal_tasktype: Optional[str] = Field(default=UNSET, alias="dealTasktype")
    done_automation: Optional[Any] = Field(default=UNSET, alias="doneAutomation")
    donedate: Optional[Any] = UNSET
    duedate: Optional[str] = UNSET
    duration: Optional[str] = UNSET
    edate: Optional[str] = UNSET
    id: Optional[str] = UNSET
    links: Optional[LinksDealTaskDealTasktypesDealTasksResponse] = UNSET
    note: Optional[str] = UNSET
    owner: Optional[Owner] = UNSET
    relid: Optional[str] = UNSET
    reltype: Optional[str] = UNSET
    status: Optional[str] = UNSET
    title: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    user: Optional[str] = UNSET


class DealTaskDealTasktypesDealTasksResponseDict(TypedDict):
    automation: NotRequired[Any]
    cdate: NotRequired[str]
    deal_tasktype: NotRequired[str]
    done_automation: NotRequired[Any]
    donedate: NotRequired[Any]
    duedate: NotRequired[str]
    duration: NotRequired[str]
    edate: NotRequired[str]
    id: NotRequired[str]
    links: NotRequired[LinksDealTaskDealTasktypesDealTasksResponseDict]
    note: NotRequired[str]
    owner: NotRequired[OwnerDict]
    relid: NotRequired[str]
    reltype: NotRequired[str]
    status: NotRequired[str]
    title: NotRequired[str]
    udate: NotRequired[str]
    user: NotRequired[str]

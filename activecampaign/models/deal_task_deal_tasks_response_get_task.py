from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal_task import LinksDealTask, LinksDealTaskDict
from .owner import Owner, OwnerDict


class DealTaskDealTasksResponseGetTask(SdkBaseModel):
    relid: Optional[str] = UNSET
    reltype: Optional[str] = UNSET
    deal_tasktype: Optional[str] = Field(default=UNSET, alias="dealTasktype")
    user: Optional[str] = UNSET
    assignee: Optional[str] = UNSET
    automation: Optional[Any] = UNSET
    cdate: Optional[str] = UNSET
    duedate: Optional[str] = UNSET
    edate: Optional[str] = UNSET
    duration: Optional[str] = UNSET
    status: Optional[str] = UNSET
    title: Optional[str] = UNSET
    note: Optional[str] = UNSET
    donedate: Optional[Any] = UNSET
    done_automation: Optional[Any] = Field(default=UNSET, alias="doneAutomation")
    udate: Optional[str] = UNSET
    owner: Optional[Owner] = UNSET
    id: Optional[str] = UNSET
    outcome_id: int = Field(default=0, alias="outcomeId")
    outcome_info: Optional[str] = Field(default=UNSET, alias="outcomeInfo")
    links: Optional[LinksDealTask] = UNSET


class DealTaskDealTasksResponseGetTaskDict(TypedDict):
    relid: NotRequired[str]
    reltype: NotRequired[str]
    deal_tasktype: NotRequired[str]
    user: NotRequired[str]
    assignee: NotRequired[str]
    automation: NotRequired[Any]
    cdate: NotRequired[str]
    duedate: NotRequired[str]
    edate: NotRequired[str]
    duration: NotRequired[str]
    status: NotRequired[str]
    title: NotRequired[str]
    note: NotRequired[str]
    donedate: NotRequired[Any]
    done_automation: NotRequired[Any]
    udate: NotRequired[str]
    owner: NotRequired[OwnerDict]
    id: NotRequired[str]
    outcome_id: NotRequired[int]
    outcome_info: NotRequired[str]
    links: NotRequired[LinksDealTaskDict]

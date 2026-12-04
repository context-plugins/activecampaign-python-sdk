from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal_task import LinksDealTask, LinksDealTaskDict
from .owner import Owner, OwnerDict


class DealTaskDealTasksResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    duedate: Optional[str] = UNSET
    edate: Optional[str] = UNSET
    status: int = 0
    title: Optional[Any] = UNSET
    note: Optional[str] = UNSET
    relid: Optional[str] = UNSET
    reltype: Optional[str] = UNSET
    deal_tasktype: Optional[str] = Field(default=UNSET, alias="dealTasktype")
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    automation: Optional[Any] = UNSET
    done_automation: Optional[Any] = Field(default=UNSET, alias="doneAutomation")
    user: Optional[str] = UNSET
    assignee: Optional[str] = UNSET
    owner: Optional[Owner] = UNSET
    outcome_id: Optional[Any] = Field(default=UNSET, alias="outcomeId")
    outcome_info: Optional[Any] = Field(default=UNSET, alias="outcomeInfo")
    links: Optional[LinksDealTask] = UNSET


class DealTaskDealTasksResponseDict(TypedDict):
    id: NotRequired[str]
    duedate: NotRequired[str]
    edate: NotRequired[str]
    status: NotRequired[int]
    title: NotRequired[Any]
    note: NotRequired[str]
    relid: NotRequired[str]
    reltype: NotRequired[str]
    deal_tasktype: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    automation: NotRequired[Any]
    done_automation: NotRequired[Any]
    user: NotRequired[str]
    assignee: NotRequired[str]
    owner: NotRequired[OwnerDict]
    outcome_id: NotRequired[Any]
    outcome_info: NotRequired[Any]
    links: NotRequired[LinksDealTaskDict]

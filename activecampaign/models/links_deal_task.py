from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksDealTask(SdkBaseModel):
    activities: Optional[str] = UNSET
    automation: Optional[str] = UNSET
    deal_tasktype: Optional[str] = Field(default=UNSET, alias="dealTasktype")
    done_automation: Optional[str] = Field(default=UNSET, alias="doneAutomation")
    notes: Optional[str] = UNSET
    owner: Optional[str] = UNSET
    task_notifications: Optional[str] = Field(default=UNSET, alias="taskNotifications")
    user: Optional[str] = UNSET
    assignee: Optional[str] = UNSET


class LinksDealTaskDict(TypedDict):
    activities: NotRequired[str]
    automation: NotRequired[str]
    deal_tasktype: NotRequired[str]
    done_automation: NotRequired[str]
    notes: NotRequired[str]
    owner: NotRequired[str]
    task_notifications: NotRequired[str]
    user: NotRequired[str]
    assignee: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class DealTask(SdkBaseModel):
    title: Optional[str] = UNSET
    """The title to be assigned to the task"""

    owner_type: str = Field(default="deal", alias="ownerType")
    """The name of the relating object. Valid values are ``contact`` or ``deal``. (see relationships table)"""

    relid: int
    """The id of the relational object for this task"""

    status: Optional[int] = UNSET
    """Task status means complete or incomplete. 1 is complete and 0 is incomplete."""

    note: Optional[str] = UNSET
    """The content describing the task"""

    duedate: Date
    """Due date of the task"""

    deal_tasktype: int = Field(alias="dealTasktype")
    """The type of the task based on the available Task Types in the account"""

    assignee: Optional[int] = UNSET
    """The id of an user the task will be assigned to"""

    trigger_automation_on_create: Optional[int] = Field(default=UNSET, alias="triggerAutomationOnCreate")
    """Id of an automation that will be triggered when the task is created."""

    done_automation: Optional[int] = Field(default=UNSET, alias="doneAutomation")
    """Id of an automation that will be triggered when the task is completed."""


class DealTaskDict(TypedDict):
    title: NotRequired[str]
    owner_type: NotRequired[str]
    relid: int
    status: NotRequired[int]
    note: NotRequired[str]
    duedate: Date
    deal_tasktype: int
    assignee: NotRequired[int]
    trigger_automation_on_create: NotRequired[int]
    done_automation: NotRequired[int]

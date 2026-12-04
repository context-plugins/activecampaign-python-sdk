from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class DealTaskDealTasksRequest(SdkBaseModel):
    title: Optional[str] = UNSET
    """The title to be assigned to the task"""

    owner_type: str = Field(default="deal", alias="ownerType")
    """The name of the relating object. Valid values are ``contact`` or ``deal``. (see relationships table)"""

    relid: Optional[int] = UNSET
    """The id of the relational object for this task"""

    status: Optional[int] = UNSET
    """Task status means complete or incomplete. 1 is complete and 0 is incomplete."""

    note: Optional[str] = UNSET
    """The content describing the task"""

    duedate: Optional[Date] = UNSET
    """Due date of the task"""

    deal_tasktype: Optional[int] = Field(default=UNSET, alias="dealTasktype")
    """The type of the task based on the available Task Types in the account"""

    assignee: Optional[int] = UNSET
    """The id of an user the task will be assigned to"""

    outcome_id: Optional[int] = Field(default=UNSET, alias="outcomeId")
    """Task outcome's id is required at the time of task being completed."""

    outcome_info: Optional[str] = Field(default=UNSET, alias="outcomeInfo")
    """More information about task completion with the outcome selection."""


class DealTaskDealTasksRequestDict(TypedDict):
    title: NotRequired[str]
    owner_type: NotRequired[str]
    relid: NotRequired[int]
    status: NotRequired[int]
    note: NotRequired[str]
    duedate: NotRequired[Date]
    deal_tasktype: NotRequired[int]
    assignee: NotRequired[int]
    outcome_id: NotRequired[int]
    outcome_info: NotRequired[str]

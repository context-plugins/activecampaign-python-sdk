from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TaskNotificationsRequest(SdkBaseModel):
    deal_task: str = Field(alias="dealTask")
    """ID of task"""

    interval: int
    """Amount of time in minutes that a reminder will be sent to a task assignee ahead of task's due date."""


class TaskNotificationsRequestDict(TypedDict):
    deal_task: str
    interval: int

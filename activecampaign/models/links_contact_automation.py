from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksContactAutomation(SdkBaseModel):
    automation: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    contact_goals: Optional[str] = Field(default=UNSET, alias="contactGoals")
    automation_logs: Optional[str] = Field(default=UNSET, alias="automationLogs")


class LinksContactAutomationDict(TypedDict):
    automation: NotRequired[str]
    contact: NotRequired[str]
    contact_goals: NotRequired[str]
    automation_logs: NotRequired[str]

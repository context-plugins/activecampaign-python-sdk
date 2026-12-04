from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksWithAutomation(SdkBaseModel):
    automation: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    contact_goals: Optional[str] = Field(default=UNSET, alias="contactGoals")


class LinksWithAutomationDict(TypedDict):
    automation: NotRequired[str]
    contact: NotRequired[str]
    contact_goals: NotRequired[str]

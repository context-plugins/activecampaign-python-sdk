from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksContactGoal(SdkBaseModel):
    goal: Optional[str] = UNSET
    automation: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    contact_automation: Optional[str] = Field(default=UNSET, alias="contactAutomation")
    contact_goal_lists: Optional[str] = Field(default=UNSET, alias="contactGoalLists")
    contact_goal_tags: Optional[str] = Field(default=UNSET, alias="contactGoalTags")


class LinksContactGoalDict(TypedDict):
    goal: NotRequired[str]
    automation: NotRequired[str]
    contact: NotRequired[str]
    contact_automation: NotRequired[str]
    contact_goal_lists: NotRequired[str]
    contact_goal_tags: NotRequired[str]

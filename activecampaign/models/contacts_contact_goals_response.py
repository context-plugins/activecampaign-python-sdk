from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_goal import ContactGoal, ContactGoalDict


class ContactsContactGoalsResponse(SdkBaseModel):
    contact_goals: Optional[list[ContactGoal]] = Field(default=UNSET, alias="contactGoals")


class ContactsContactGoalsResponseDict(TypedDict):
    contact_goals: NotRequired[list[ContactGoalDict]]

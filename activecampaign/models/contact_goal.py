from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_contact_goal import LinksContactGoal, LinksContactGoalDict


class ContactGoal(SdkBaseModel):
    goalid: Optional[str] = UNSET
    seriesid: Optional[str] = UNSET
    subscriberid: Optional[str] = UNSET
    subscriberseriesid: Optional[str] = UNSET
    timespan: Optional[str] = UNSET
    tstamp: Optional[str] = UNSET
    links: Optional[LinksContactGoal] = UNSET
    id: Optional[str] = UNSET
    goal: Optional[str] = UNSET
    automation: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    contact_automation: Optional[str] = Field(default=UNSET, alias="contactAutomation")


class ContactGoalDict(TypedDict):
    goalid: NotRequired[str]
    seriesid: NotRequired[str]
    subscriberid: NotRequired[str]
    subscriberseriesid: NotRequired[str]
    timespan: NotRequired[str]
    tstamp: NotRequired[str]
    links: NotRequired[LinksContactGoalDict]
    id: NotRequired[str]
    goal: NotRequired[str]
    automation: NotRequired[str]
    contact: NotRequired[str]
    contact_automation: NotRequired[str]

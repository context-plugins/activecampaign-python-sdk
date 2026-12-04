from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksAutomation(SdkBaseModel):
    campaigns: Optional[str] = UNSET
    contact_goals: Optional[str] = Field(default=UNSET, alias="contactGoals")
    contact_automations: Optional[str] = Field(default=UNSET, alias="contactAutomations")
    blocks: Optional[str] = UNSET
    goals: Optional[str] = UNSET
    sms: Optional[str] = UNSET
    sitemessages: Optional[str] = UNSET
    triggers: Optional[str] = UNSET


class LinksAutomationDict(TypedDict):
    campaigns: NotRequired[str]
    contact_goals: NotRequired[str]
    contact_automations: NotRequired[str]
    blocks: NotRequired[str]
    goals: NotRequired[str]
    sms: NotRequired[str]
    sitemessages: NotRequired[str]
    triggers: NotRequired[str]

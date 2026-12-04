from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3CalendarsApi(SdkBaseModel):
    calendar_rels: Optional[str] = Field(default=UNSET, alias="calendarRels")
    calendar_users: Optional[str] = Field(default=UNSET, alias="calendarUsers")


class LinksActiveCampaignApiV3CalendarsApiDict(TypedDict):
    calendar_rels: NotRequired[str]
    calendar_users: NotRequired[str]

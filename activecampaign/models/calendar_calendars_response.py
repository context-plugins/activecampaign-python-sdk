from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_calendars_api import (
    LinksActiveCampaignApiV3CalendarsApi,
    LinksActiveCampaignApiV3CalendarsApiDict,
)


class CalendarCalendarsResponse(SdkBaseModel):
    title: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    userid: Optional[str] = UNSET
    notification: int = 0
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    token: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3CalendarsApi] = UNSET
    id: Optional[str] = UNSET


class CalendarCalendarsResponseDict(TypedDict):
    title: NotRequired[str]
    type_: NotRequired[str]
    userid: NotRequired[str]
    notification: NotRequired[int]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    token: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3CalendarsApiDict]
    id: NotRequired[str]

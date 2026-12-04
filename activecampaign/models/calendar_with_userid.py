from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_calendars_api import (
    LinksActiveCampaignApiV3CalendarsApi,
    LinksActiveCampaignApiV3CalendarsApiDict,
)


class CalendarWithUserid(SdkBaseModel):
    userid: Optional[str] = UNSET
    title: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    token: Optional[str] = UNSET
    notification: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3CalendarsApi] = UNSET
    id: Optional[str] = UNSET


class CalendarWithUseridDict(TypedDict):
    userid: NotRequired[str]
    title: NotRequired[str]
    type_: NotRequired[str]
    token: NotRequired[str]
    notification: NotRequired[str]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3CalendarsApiDict]
    id: NotRequired[str]

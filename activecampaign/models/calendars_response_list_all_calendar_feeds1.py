from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calendar_with_userid import CalendarWithUserid, CalendarWithUseridDict


class CalendarsResponseListAllCalendarFeeds1(SdkBaseModel):
    calendar: Optional[CalendarWithUserid] = UNSET


class CalendarsResponseListAllCalendarFeeds1Dict(TypedDict):
    calendar: NotRequired[CalendarWithUseridDict]

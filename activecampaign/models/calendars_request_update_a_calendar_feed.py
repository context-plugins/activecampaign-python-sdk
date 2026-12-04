from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calendar_calendars_request import CalendarCalendarsRequest, CalendarCalendarsRequestDict


class CalendarsRequestUpdateACalendarFeed(SdkBaseModel):
    calendar: Optional[CalendarCalendarsRequest] = UNSET


class CalendarsRequestUpdateACalendarFeedDict(TypedDict):
    calendar: NotRequired[CalendarCalendarsRequestDict]

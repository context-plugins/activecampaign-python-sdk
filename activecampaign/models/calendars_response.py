from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calendar_calendars_response import CalendarCalendarsResponse, CalendarCalendarsResponseDict


class CalendarsResponse(SdkBaseModel):
    calendar: Optional[CalendarCalendarsResponse] = UNSET


class CalendarsResponseDict(TypedDict):
    calendar: NotRequired[CalendarCalendarsResponseDict]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calendar import Calendar, CalendarDict


class CalendarsRequest(SdkBaseModel):
    calendar: Optional[Calendar] = UNSET


class CalendarsRequestDict(TypedDict):
    calendar: NotRequired[CalendarDict]

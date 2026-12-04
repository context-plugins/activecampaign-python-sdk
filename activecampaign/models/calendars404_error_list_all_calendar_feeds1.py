from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Calendars404ErrorListAllCalendarFeeds1(SdkBaseModel):
    message: Optional[str] = UNSET


class Calendars404ErrorListAllCalendarFeeds1Dict(TypedDict):
    message: NotRequired[str]

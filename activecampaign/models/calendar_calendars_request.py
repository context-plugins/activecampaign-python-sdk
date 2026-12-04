from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CalendarCalendarsRequest(SdkBaseModel):
    title: Optional[str] = UNSET
    """Title of the calendar feed"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Possible Values: 'All', 'Deals', or 'Contacts'"""

    notification: Optional[bool] = UNSET
    """Whether or not this calendar has notifications"""


class CalendarCalendarsRequestDict(TypedDict):
    title: NotRequired[str]
    type_: NotRequired[str]
    notification: NotRequired[bool]

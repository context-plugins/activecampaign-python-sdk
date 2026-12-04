from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Calendar(SdkBaseModel):
    title: str
    """Title of the calendar feed"""

    type_: str = Field(alias="type")
    """Possible Values: 'All', 'Deals', or 'Contacts'"""

    notification: Optional[bool] = UNSET
    """Whether or not this calendar has notifications"""


class CalendarDict(TypedDict):
    title: str
    type_: str
    notification: NotRequired[bool]

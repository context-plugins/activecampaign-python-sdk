from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_event import LocalEvent, LocalEventDict


class LocaleventRequest(SdkBaseModel):
    local_event: Optional[LocalEvent] = Field(default=UNSET, alias="localEvent")
    """Data about local event sent by TrackCmp"""


class LocaleventRequestDict(TypedDict):
    local_event: NotRequired[LocalEventDict]

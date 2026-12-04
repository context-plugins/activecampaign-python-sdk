from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_tracking import EventTracking, EventTrackingDict


class EventTrackingRequest(SdkBaseModel):
    event_tracking: Optional[EventTracking] = Field(default=UNSET, alias="eventTracking")


class EventTrackingRequestDict(TypedDict):
    event_tracking: NotRequired[EventTrackingDict]

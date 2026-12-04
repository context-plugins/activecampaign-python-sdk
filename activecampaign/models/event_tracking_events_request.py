from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_tracking_event import EventTrackingEvent, EventTrackingEventDict


class EventTrackingEventsRequest(SdkBaseModel):
    event_tracking_event: Optional[EventTrackingEvent] = Field(default=UNSET, alias="eventTrackingEvent")


class EventTrackingEventsRequestDict(TypedDict):
    event_tracking_event: NotRequired[EventTrackingEventDict]

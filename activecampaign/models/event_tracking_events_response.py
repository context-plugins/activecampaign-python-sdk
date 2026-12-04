from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_tracking_event_event_tracking_events_response import (
    EventTrackingEventEventTrackingEventsResponse,
    EventTrackingEventEventTrackingEventsResponseDict,
)


class EventTrackingEventsResponse(SdkBaseModel):
    event_tracking_event: Optional[EventTrackingEventEventTrackingEventsResponse] = Field(
        default=UNSET, alias="eventTrackingEvent"
    )


class EventTrackingEventsResponseDict(TypedDict):
    event_tracking_event: NotRequired[EventTrackingEventEventTrackingEventsResponseDict]

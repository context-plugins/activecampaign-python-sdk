from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EventTrackingEvent(SdkBaseModel):
    name: str
    """The name of the event"""


class EventTrackingEventDict(TypedDict):
    name: str

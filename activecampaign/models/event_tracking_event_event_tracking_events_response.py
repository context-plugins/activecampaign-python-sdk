from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventTrackingEventEventTrackingEventsResponse(SdkBaseModel):
    name: Optional[str] = UNSET


class EventTrackingEventEventTrackingEventsResponseDict(TypedDict):
    name: NotRequired[str]

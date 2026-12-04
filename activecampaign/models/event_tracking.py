from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EventTracking(SdkBaseModel):
    enabled: bool
    """Whether event tracking should be enabled"""


class EventTrackingDict(TypedDict):
    enabled: bool

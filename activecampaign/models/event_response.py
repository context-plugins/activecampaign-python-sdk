from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventResponse(SdkBaseModel):
    success: int = 0
    message: Optional[str] = UNSET


class EventResponseDict(TypedDict):
    success: NotRequired[int]
    message: NotRequired[str]

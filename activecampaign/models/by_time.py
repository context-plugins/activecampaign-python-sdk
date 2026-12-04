from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ByTime(SdkBaseModel):
    stmt: Optional[str] = UNSET
    time: float = 0.0


class ByTimeDict(TypedDict):
    stmt: NotRequired[str]
    time: NotRequired[float]

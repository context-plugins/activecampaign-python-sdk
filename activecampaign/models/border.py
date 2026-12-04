from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Border(SdkBaseModel):
    width: int = 0
    style: Optional[str] = UNSET
    color: Optional[str] = UNSET
    radius: int = 0


class BorderDict(TypedDict):
    width: NotRequired[int]
    style: NotRequired[str]
    color: NotRequired[str]
    radius: NotRequired[int]

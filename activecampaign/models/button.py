from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .border import Border, BorderDict


class Button(SdkBaseModel):
    padding: int = 0
    background: Optional[str] = UNSET
    fontcolor: Optional[str] = UNSET
    border: Optional[Border] = UNSET


class ButtonDict(TypedDict):
    padding: NotRequired[int]
    background: NotRequired[str]
    fontcolor: NotRequired[str]
    border: NotRequired[BorderDict]

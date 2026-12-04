from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .border import Border, BorderDict
from .button import Button, ButtonDict


class Style(SdkBaseModel):
    background: Optional[str] = UNSET
    dark: bool = True
    fontcolor: Optional[str] = UNSET
    layout: Optional[str] = UNSET
    border: Optional[Border] = UNSET
    width: int = 0
    ac_branding: bool = True
    button: Optional[Button] = UNSET
    customcss: Optional[str] = UNSET


class StyleDict(TypedDict):
    background: NotRequired[str]
    dark: NotRequired[bool]
    fontcolor: NotRequired[str]
    layout: NotRequired[str]
    border: NotRequired[BorderDict]
    width: NotRequired[int]
    ac_branding: NotRequired[bool]
    button: NotRequired[ButtonDict]
    customcss: NotRequired[str]

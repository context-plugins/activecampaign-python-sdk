from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksBounceLog(SdkBaseModel):
    bounce: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    campaign: Optional[str] = UNSET
    message: Optional[str] = UNSET
    code: Optional[str] = UNSET


class LinksBounceLogDict(TypedDict):
    bounce: NotRequired[str]
    contact: NotRequired[str]
    campaign: NotRequired[str]
    message: NotRequired[str]
    code: NotRequired[str]

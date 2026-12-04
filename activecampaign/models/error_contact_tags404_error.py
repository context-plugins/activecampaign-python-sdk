from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorContactTags404Error(SdkBaseModel):
    status: int = 0
    title: Optional[str] = UNSET
    detail: Optional[str] = UNSET


class ErrorContactTags404ErrorDict(TypedDict):
    status: NotRequired[int]
    title: NotRequired[str]
    detail: NotRequired[str]

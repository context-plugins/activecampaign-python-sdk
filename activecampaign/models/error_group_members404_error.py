from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorGroupMembers404Error(SdkBaseModel):
    status: int = 0
    title: Optional[str] = UNSET


class ErrorGroupMembers404ErrorDict(TypedDict):
    status: NotRequired[int]
    title: NotRequired[str]

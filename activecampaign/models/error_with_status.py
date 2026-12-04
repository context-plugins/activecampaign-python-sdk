from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorWithStatus(SdkBaseModel):
    status: int = 0
    title: Optional[str] = UNSET


class ErrorWithStatusDict(TypedDict):
    status: NotRequired[int]
    title: NotRequired[str]

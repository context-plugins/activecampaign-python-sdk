from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Reply(SdkBaseModel):
    message: Optional[str] = UNSET
    date: Optional[RFC3339DateTime] = UNSET
    """Timestamp in CST"""


class ReplyDict(TypedDict):
    message: NotRequired[str]
    date: NotRequired[RFC3339DateTime]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskOutccomes404Error(SdkBaseModel):
    message: Optional[str] = UNSET


class TaskOutccomes404ErrorDict(TypedDict):
    message: NotRequired[str]

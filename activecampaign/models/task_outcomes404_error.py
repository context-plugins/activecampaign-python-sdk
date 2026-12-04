from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskOutcomes404Error(SdkBaseModel):
    message: Optional[str] = UNSET


class TaskOutcomes404ErrorDict(TypedDict):
    message: NotRequired[str]

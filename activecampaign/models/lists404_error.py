from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Lists404Error(SdkBaseModel):
    message: Optional[str] = UNSET


class Lists404ErrorDict(TypedDict):
    message: NotRequired[str]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Tags404ErrorModel(SdkBaseModel):
    message: Optional[str] = UNSET


class Tags404ErrorModelDict(TypedDict):
    message: NotRequired[str]

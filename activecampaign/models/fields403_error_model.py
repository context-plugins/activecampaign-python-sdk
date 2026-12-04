from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Fields403ErrorModel(SdkBaseModel):
    message: Optional[str] = UNSET


class Fields403ErrorModelDict(TypedDict):
    message: NotRequired[str]

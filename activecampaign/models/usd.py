from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Usd(SdkBaseModel):
    currency: Optional[str] = UNSET
    total: Optional[str] = UNSET
    value: Optional[str] = UNSET


class UsdDict(TypedDict):
    currency: NotRequired[str]
    total: NotRequired[str]
    value: NotRequired[str]

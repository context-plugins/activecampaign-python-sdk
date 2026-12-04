from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Header(SdkBaseModel):
    key: Optional[str] = UNSET
    value: Optional[str] = UNSET


class HeaderDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]

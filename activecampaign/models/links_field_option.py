from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksFieldOption(SdkBaseModel):
    field: Optional[str] = UNSET


class LinksFieldOptionDict(TypedDict):
    field: NotRequired[str]

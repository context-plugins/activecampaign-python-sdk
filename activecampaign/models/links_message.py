from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksMessage(SdkBaseModel):
    user: Optional[str] = UNSET


class LinksMessageDict(TypedDict):
    user: NotRequired[str]

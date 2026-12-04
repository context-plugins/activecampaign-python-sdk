from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksConnection(SdkBaseModel):
    options: Optional[str] = UNSET
    customers: Optional[str] = UNSET


class LinksConnectionDict(TypedDict):
    options: NotRequired[str]
    customers: NotRequired[str]

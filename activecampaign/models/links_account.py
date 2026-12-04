from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksAccount(SdkBaseModel):
    notes: Optional[str] = UNSET


class LinksAccountDict(TypedDict):
    notes: NotRequired[str]

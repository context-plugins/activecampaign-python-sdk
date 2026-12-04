from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksAccountContact(SdkBaseModel):
    account: Optional[str] = UNSET
    contact: Optional[str] = UNSET


class LinksAccountContactDict(TypedDict):
    account: NotRequired[str]
    contact: NotRequired[str]

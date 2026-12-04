from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksContactDeal(SdkBaseModel):
    deal: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    role: Optional[str] = UNSET


class LinksContactDealDict(TypedDict):
    deal: NotRequired[str]
    contact: NotRequired[str]
    role: NotRequired[str]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_with_deal import LinksWithDeal, LinksWithDealDict


class ContactDealContactDealsResponse(SdkBaseModel):
    contact: int = 0
    deal: int = 0
    cdate: Optional[str] = UNSET
    links: Optional[LinksWithDeal] = UNSET
    id: Optional[str] = UNSET


class ContactDealContactDealsResponseDict(TypedDict):
    contact: NotRequired[int]
    deal: NotRequired[int]
    cdate: NotRequired[str]
    links: NotRequired[LinksWithDealDict]
    id: NotRequired[str]

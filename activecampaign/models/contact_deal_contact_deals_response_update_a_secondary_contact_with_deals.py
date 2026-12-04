from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_with_deal import LinksWithDeal, LinksWithDealDict


class ContactDealContactDealsResponseUpdateASecondaryContactWithDeals(SdkBaseModel):
    deal: Optional[str] = UNSET
    contact: int = 0
    role: int = 0
    cdate: Optional[str] = UNSET
    links: Optional[LinksWithDeal] = UNSET
    id: Optional[str] = UNSET


class ContactDealContactDealsResponseUpdateASecondaryContactWithDealsDict(TypedDict):
    deal: NotRequired[str]
    contact: NotRequired[int]
    role: NotRequired[int]
    cdate: NotRequired[str]
    links: NotRequired[LinksWithDealDict]
    id: NotRequired[str]

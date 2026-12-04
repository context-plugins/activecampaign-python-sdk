from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_with_deal import LinksWithDeal, LinksWithDealDict


class ContactDealContactDealsResponseRetrieveASecondaryContact(SdkBaseModel):
    deal: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    links: Optional[LinksWithDeal] = UNSET
    id: Optional[str] = UNSET


class ContactDealContactDealsResponseRetrieveASecondaryContactDict(TypedDict):
    deal: NotRequired[str]
    contact: NotRequired[str]
    cdate: NotRequired[str]
    links: NotRequired[LinksWithDealDict]
    id: NotRequired[str]

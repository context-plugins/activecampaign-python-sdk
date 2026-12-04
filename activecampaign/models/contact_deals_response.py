from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_deal_contact_deals_response import ContactDealContactDealsResponse, ContactDealContactDealsResponseDict
from .deal_contact_deals_response import DealContactDealsResponse, DealContactDealsResponseDict


class ContactDealsResponse(SdkBaseModel):
    deals: Optional[list[DealContactDealsResponse]] = UNSET
    contact_deal: Optional[ContactDealContactDealsResponse] = Field(default=UNSET, alias="contactDeal")


class ContactDealsResponseDict(TypedDict):
    deals: NotRequired[list[DealContactDealsResponseDict]]
    contact_deal: NotRequired[ContactDealContactDealsResponseDict]

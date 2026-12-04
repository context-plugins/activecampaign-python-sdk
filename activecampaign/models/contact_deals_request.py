from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_deal_contact_deals_request import ContactDealContactDealsRequest, ContactDealContactDealsRequestDict


class ContactDealsRequest(SdkBaseModel):
    contact_deal: Optional[ContactDealContactDealsRequest] = Field(default=UNSET, alias="contactDeal")


class ContactDealsRequestDict(TypedDict):
    contact_deal: NotRequired[ContactDealContactDealsRequestDict]

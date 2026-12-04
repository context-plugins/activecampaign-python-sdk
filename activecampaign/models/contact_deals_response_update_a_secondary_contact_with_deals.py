from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_deal_contact_deals_response_update_a_secondary_contact_with_deals import (
    ContactDealContactDealsResponseUpdateASecondaryContactWithDeals,
    ContactDealContactDealsResponseUpdateASecondaryContactWithDealsDict,
)
from .deal_contact_deals_response import DealContactDealsResponse, DealContactDealsResponseDict


class ContactDealsResponseUpdateASecondaryContactWithDeals(SdkBaseModel):
    deals: Optional[list[DealContactDealsResponse]] = UNSET
    contact_deal: Optional[ContactDealContactDealsResponseUpdateASecondaryContactWithDeals] = Field(
        default=UNSET, alias="contactDeal"
    )


class ContactDealsResponseUpdateASecondaryContactWithDealsDict(TypedDict):
    deals: NotRequired[list[DealContactDealsResponseDict]]
    contact_deal: NotRequired[ContactDealContactDealsResponseUpdateASecondaryContactWithDealsDict]

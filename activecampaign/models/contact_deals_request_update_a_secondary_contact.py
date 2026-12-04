from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_deal_contact_deals_request_update_a_secondary_contact import (
    ContactDealContactDealsRequestUpdateASecondaryContact,
    ContactDealContactDealsRequestUpdateASecondaryContactDict,
)


class ContactDealsRequestUpdateASecondaryContact(SdkBaseModel):
    contact_deal: Optional[ContactDealContactDealsRequestUpdateASecondaryContact] = Field(
        default=UNSET, alias="contactDeal"
    )


class ContactDealsRequestUpdateASecondaryContactDict(TypedDict):
    contact_deal: NotRequired[ContactDealContactDealsRequestUpdateASecondaryContactDict]

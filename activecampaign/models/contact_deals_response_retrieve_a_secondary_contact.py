from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_deal_contact_deals_response_retrieve_a_secondary_contact import (
    ContactDealContactDealsResponseRetrieveASecondaryContact,
    ContactDealContactDealsResponseRetrieveASecondaryContactDict,
)


class ContactDealsResponseRetrieveASecondaryContact(SdkBaseModel):
    contact_deal: Optional[ContactDealContactDealsResponseRetrieveASecondaryContact] = Field(
        default=UNSET, alias="contactDeal"
    )


class ContactDealsResponseRetrieveASecondaryContactDict(TypedDict):
    contact_deal: NotRequired[ContactDealContactDealsResponseRetrieveASecondaryContactDict]

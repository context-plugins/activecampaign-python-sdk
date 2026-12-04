from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_contacts_contact_deals_response import (
    ContactContactsContactDealsResponse,
    ContactContactsContactDealsResponseDict,
)
from .contact_deal import ContactDeal, ContactDealDict
from .deal_contacts_contact_deals_response import DealContactsContactDealsResponse, DealContactsContactDealsResponseDict


class ContactsContactDealsResponse(SdkBaseModel):
    contacts: Optional[list[ContactContactsContactDealsResponse]] = UNSET
    deals: Optional[list[DealContactsContactDealsResponse]] = UNSET
    contact_deals: Optional[list[ContactDeal]] = Field(default=UNSET, alias="contactDeals")


class ContactsContactDealsResponseDict(TypedDict):
    contacts: NotRequired[list[ContactContactsContactDealsResponseDict]]
    deals: NotRequired[list[DealContactsContactDealsResponseDict]]
    contact_deals: NotRequired[list[ContactDealDict]]

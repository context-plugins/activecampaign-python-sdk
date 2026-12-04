from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_deal_contact_deals_response_list_all_secondary_contacts import (
    ContactDealContactDealsResponseListAllSecondaryContacts,
    ContactDealContactDealsResponseListAllSecondaryContactsDict,
)
from .meta_contact_deals_response import MetaContactDealsResponse, MetaContactDealsResponseDict


class ContactDealsResponseListAllSecondaryContacts(SdkBaseModel):
    contact_deals: Optional[list[ContactDealContactDealsResponseListAllSecondaryContacts]] = Field(
        default=UNSET, alias="contactDeals"
    )
    meta: Optional[MetaContactDealsResponse] = UNSET


class ContactDealsResponseListAllSecondaryContactsDict(TypedDict):
    contact_deals: NotRequired[list[ContactDealContactDealsResponseListAllSecondaryContactsDict]]
    meta: NotRequired[MetaContactDealsResponseDict]

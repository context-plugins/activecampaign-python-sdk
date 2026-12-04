from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_contacts_deals_response import DealContactsDealsResponse, DealContactsDealsResponseDict


class ContactsDealsResponse(SdkBaseModel):
    deals: Optional[list[DealContactsDealsResponse]] = UNSET


class ContactsDealsResponseDict(TypedDict):
    deals: NotRequired[list[DealContactsDealsResponseDict]]

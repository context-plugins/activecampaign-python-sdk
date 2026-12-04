from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsContactDeals404ErrorRetrieveContactDealsList(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsContactDeals404ErrorRetrieveContactDealsListDict(TypedDict):
    message: NotRequired[str]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsDeals404ErrorRetrieveContactDeals(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsDeals404ErrorRetrieveContactDealsDict(TypedDict):
    message: NotRequired[str]

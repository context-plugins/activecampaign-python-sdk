from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsAccountContacts404ErrorRetrieveContactAccountContacts(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsAccountContacts404ErrorRetrieveContactAccountContactsDict(TypedDict):
    message: NotRequired[str]

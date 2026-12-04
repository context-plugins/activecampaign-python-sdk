from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_contacts_request import ContactContactsRequest, ContactContactsRequestDict


class ContactsRequestUpdateAContactNew(SdkBaseModel):
    contact: Optional[ContactContactsRequest] = UNSET


class ContactsRequestUpdateAContactNewDict(TypedDict):
    contact: NotRequired[ContactContactsRequestDict]

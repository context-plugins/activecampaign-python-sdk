from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_contact_lists_response import ContactContactListsResponse, ContactContactListsResponseDict
from .contact_list_contact_lists_response import ContactListContactListsResponse, ContactListContactListsResponseDict


class ContactListsResponse(SdkBaseModel):
    contacts: Optional[list[ContactContactListsResponse]] = UNSET
    contact_list: Optional[ContactListContactListsResponse] = Field(default=UNSET, alias="contactList")


class ContactListsResponseDict(TypedDict):
    contacts: NotRequired[list[ContactContactListsResponseDict]]
    contact_list: NotRequired[ContactListContactListsResponseDict]

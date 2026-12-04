from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_list_contacts_contact_lists_response import (
    ContactListContactsContactListsResponse,
    ContactListContactsContactListsResponseDict,
)


class ContactsContactListsResponse(SdkBaseModel):
    contact_lists: Optional[list[ContactListContactsContactListsResponse]] = Field(default=UNSET, alias="contactLists")


class ContactsContactListsResponseDict(TypedDict):
    contact_lists: NotRequired[list[ContactListContactsContactListsResponseDict]]

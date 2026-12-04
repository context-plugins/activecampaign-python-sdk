from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_list_contact_lists_request import ContactListContactListsRequest, ContactListContactListsRequestDict


class ContactListsRequest(SdkBaseModel):
    contact_list: Optional[ContactListContactListsRequest] = Field(default=UNSET, alias="contactList")


class ContactListsRequestDict(TypedDict):
    contact_list: NotRequired[ContactListContactListsRequestDict]

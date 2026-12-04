from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_contact_with_created_timestamp import (
    AccountContactWithCreatedTimestamp,
    AccountContactWithCreatedTimestampDict,
)


class ContactsAccountContactsResponse(SdkBaseModel):
    account_contacts: Optional[list[AccountContactWithCreatedTimestamp]] = Field(default=UNSET, alias="accountContacts")


class ContactsAccountContactsResponseDict(TypedDict):
    account_contacts: NotRequired[list[AccountContactWithCreatedTimestampDict]]

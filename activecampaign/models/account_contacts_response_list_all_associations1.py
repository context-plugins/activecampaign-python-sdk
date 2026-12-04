from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_contact_with_created_timestamp import (
    AccountContactWithCreatedTimestamp,
    AccountContactWithCreatedTimestampDict,
)
from .meta_account_contacts_response import MetaAccountContactsResponse, MetaAccountContactsResponseDict


class AccountContactsResponseListAllAssociations1(SdkBaseModel):
    account_contacts: Optional[list[AccountContactWithCreatedTimestamp]] = Field(default=UNSET, alias="accountContacts")
    meta: Optional[MetaAccountContactsResponse] = UNSET


class AccountContactsResponseListAllAssociations1Dict(TypedDict):
    account_contacts: NotRequired[list[AccountContactWithCreatedTimestampDict]]
    meta: NotRequired[MetaAccountContactsResponseDict]

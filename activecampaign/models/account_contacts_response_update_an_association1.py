from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_contact_with_created_timestamp import (
    AccountContactWithCreatedTimestamp,
    AccountContactWithCreatedTimestampDict,
)


class AccountContactsResponseUpdateAnAssociation1(SdkBaseModel):
    account_contact: Optional[AccountContactWithCreatedTimestamp] = Field(default=UNSET, alias="accountContact")


class AccountContactsResponseUpdateAnAssociation1Dict(TypedDict):
    account_contact: NotRequired[AccountContactWithCreatedTimestampDict]

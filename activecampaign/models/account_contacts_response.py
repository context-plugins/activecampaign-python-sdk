from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_contact_account_contacts_response import (
    AccountContactAccountContactsResponse,
    AccountContactAccountContactsResponseDict,
)


class AccountContactsResponse(SdkBaseModel):
    account_contact: Optional[AccountContactAccountContactsResponse] = Field(default=UNSET, alias="accountContact")


class AccountContactsResponseDict(TypedDict):
    account_contact: NotRequired[AccountContactAccountContactsResponseDict]

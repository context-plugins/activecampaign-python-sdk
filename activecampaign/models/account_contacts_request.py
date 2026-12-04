from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_contact import AccountContact, AccountContactDict


class AccountContactsRequest(SdkBaseModel):
    account_contact: Optional[AccountContact] = Field(default=UNSET, alias="accountContact")


class AccountContactsRequestDict(TypedDict):
    account_contact: NotRequired[AccountContactDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_account import LinksAccount, LinksAccountDict


class AccountAccountsNotesResponseUpdateAAccountNote(SdkBaseModel):
    name: Optional[str] = UNSET
    account_url: Optional[str] = Field(default=UNSET, alias="accountUrl")
    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    updated_timestamp: Optional[str] = Field(default=UNSET, alias="updatedTimestamp")
    links: Optional[LinksAccount] = UNSET
    id: Optional[str] = UNSET


class AccountAccountsNotesResponseUpdateAAccountNoteDict(TypedDict):
    name: NotRequired[str]
    account_url: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    links: NotRequired[LinksAccountDict]
    id: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_account_contact import LinksAccountContact, LinksAccountContactDict


class AccountContactAccountContactsResponse(SdkBaseModel):
    account: int = 0
    contact: int = 0
    job_title: Optional[str] = Field(default=UNSET, alias="jobTitle")
    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    updated_timestamp: Optional[str] = Field(default=UNSET, alias="updatedTimestamp")
    links: Optional[LinksAccountContact] = UNSET
    id: Optional[str] = UNSET


class AccountContactAccountContactsResponseDict(TypedDict):
    account: NotRequired[int]
    contact: NotRequired[int]
    job_title: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    links: NotRequired[LinksAccountContactDict]
    id: NotRequired[str]

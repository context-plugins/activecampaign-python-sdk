from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_account_contact import LinksAccountContact, LinksAccountContactDict


class AccountContactWithCreatedTimestamp(SdkBaseModel):
    account: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    job_title: Optional[str] = Field(default=UNSET, alias="jobTitle")
    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    updated_timestamp: Optional[str] = Field(default=UNSET, alias="updatedTimestamp")
    links: Optional[LinksAccountContact] = UNSET
    id: Optional[str] = UNSET


class AccountContactWithCreatedTimestampDict(TypedDict):
    account: NotRequired[str]
    contact: NotRequired[str]
    job_title: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    links: NotRequired[LinksAccountContactDict]
    id: NotRequired[str]

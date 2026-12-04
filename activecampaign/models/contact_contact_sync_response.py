from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_contact import LinksContact, LinksContactDict


class ContactContactSyncResponse(SdkBaseModel):
    email: Optional[str] = UNSET
    phone: Optional[str] = UNSET
    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    email_empty: bool = True
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    orgid: Optional[str] = UNSET
    orgname: Optional[str] = UNSET
    links: Optional[LinksContact] = UNSET
    hash: Optional[str] = UNSET
    field_values: Optional[list[str]] = Field(default=UNSET, alias="fieldValues")
    id: Optional[str] = UNSET
    organization: Optional[str] = UNSET


class ContactContactSyncResponseDict(TypedDict):
    email: NotRequired[str]
    phone: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    email_empty: NotRequired[bool]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    orgid: NotRequired[str]
    orgname: NotRequired[str]
    links: NotRequired[LinksContactDict]
    hash: NotRequired[str]
    field_values: NotRequired[list[str]]
    id: NotRequired[str]
    organization: NotRequired[str]

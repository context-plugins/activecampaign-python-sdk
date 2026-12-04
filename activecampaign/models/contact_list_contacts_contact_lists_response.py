from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_contact_list import LinksContactList, LinksContactListDict


class ContactListContactsContactListsResponse(SdkBaseModel):
    contact: Optional[str] = UNSET
    list_: Optional[str] = Field(default=UNSET, alias="list")
    form: Optional[Any] = UNSET
    seriesid: Optional[str] = UNSET
    sdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    status: Optional[str] = UNSET
    responder: Optional[str] = UNSET
    sync: Optional[str] = UNSET
    unsubreason: Optional[Any] = UNSET
    campaign: Optional[Any] = UNSET
    message: Optional[Any] = UNSET
    first_name: Optional[str] = UNSET
    last_name: Optional[str] = UNSET
    ip4_sub: Optional[str] = Field(default=UNSET, alias="ip4Sub")
    sourceid: Optional[str] = UNSET
    autosync_log: Optional[Any] = Field(default=UNSET, alias="autosyncLog")
    ip4_last: Optional[str] = UNSET
    ip4_unsub: Optional[str] = Field(default=UNSET, alias="ip4Unsub")
    created_timestamp: Optional[str] = UNSET
    updated_timestamp: Optional[str] = UNSET
    created_by: Optional[Any] = UNSET
    updated_by: Optional[Any] = UNSET
    unsubscribe_automation: Optional[Any] = Field(default=UNSET, alias="unsubscribeAutomation")
    links: Optional[LinksContactList] = UNSET
    id: Optional[str] = UNSET
    automation: Optional[Any] = UNSET


class ContactListContactsContactListsResponseDict(TypedDict):
    contact: NotRequired[str]
    list_: NotRequired[str]
    form: NotRequired[Any]
    seriesid: NotRequired[str]
    sdate: NotRequired[str]
    udate: NotRequired[str]
    status: NotRequired[str]
    responder: NotRequired[str]
    sync: NotRequired[str]
    unsubreason: NotRequired[Any]
    campaign: NotRequired[Any]
    message: NotRequired[Any]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    ip4_sub: NotRequired[str]
    sourceid: NotRequired[str]
    autosync_log: NotRequired[Any]
    ip4_last: NotRequired[str]
    ip4_unsub: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    created_by: NotRequired[Any]
    updated_by: NotRequired[Any]
    unsubscribe_automation: NotRequired[Any]
    links: NotRequired[LinksContactListDict]
    id: NotRequired[str]
    automation: NotRequired[Any]

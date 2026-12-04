from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_with_bounce_logs import LinksWithBounceLogs, LinksWithBounceLogsDict


class ContactContactsResponseGetContact(SdkBaseModel):
    cdate: Optional[str] = UNSET
    email: Optional[str] = UNSET
    phone: Optional[str] = UNSET
    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    orgid: Optional[str] = UNSET
    segmentio_id: Optional[str] = UNSET
    bounced_hard: Optional[str] = UNSET
    bounced_soft: Optional[str] = UNSET
    bounced_date: Optional[Any] = UNSET
    ip: Optional[str] = UNSET
    ua: Optional[Any] = UNSET
    hash: Optional[str] = UNSET
    socialdata_lastcheck: Optional[Any] = UNSET
    email_local: Optional[str] = UNSET
    email_domain: Optional[str] = UNSET
    sentcnt: Optional[str] = UNSET
    rating_tstamp: Optional[Any] = UNSET
    gravatar: Optional[str] = UNSET
    deleted: Optional[str] = UNSET
    adate: Optional[Any] = UNSET
    udate: Optional[Any] = UNSET
    edate: Optional[Any] = UNSET
    contact_automations: Optional[list[str]] = Field(default=UNSET, alias="contactAutomations")
    contact_lists: Optional[list[str]] = Field(default=UNSET, alias="contactLists")
    field_values: Optional[list[str]] = Field(default=UNSET, alias="fieldValues")
    geo_ips: Optional[list[str]] = Field(default=UNSET, alias="geoIps")
    deals: Optional[list[str]] = UNSET
    account_contacts: Optional[list[str]] = Field(default=UNSET, alias="accountContacts")
    links: Optional[LinksWithBounceLogs] = UNSET
    id: Optional[str] = UNSET
    organization: Optional[Any] = UNSET


class ContactContactsResponseGetContactDict(TypedDict):
    cdate: NotRequired[str]
    email: NotRequired[str]
    phone: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    orgid: NotRequired[str]
    segmentio_id: NotRequired[str]
    bounced_hard: NotRequired[str]
    bounced_soft: NotRequired[str]
    bounced_date: NotRequired[Any]
    ip: NotRequired[str]
    ua: NotRequired[Any]
    hash: NotRequired[str]
    socialdata_lastcheck: NotRequired[Any]
    email_local: NotRequired[str]
    email_domain: NotRequired[str]
    sentcnt: NotRequired[str]
    rating_tstamp: NotRequired[Any]
    gravatar: NotRequired[str]
    deleted: NotRequired[str]
    adate: NotRequired[Any]
    udate: NotRequired[Any]
    edate: NotRequired[Any]
    contact_automations: NotRequired[list[str]]
    contact_lists: NotRequired[list[str]]
    field_values: NotRequired[list[str]]
    geo_ips: NotRequired[list[str]]
    deals: NotRequired[list[str]]
    account_contacts: NotRequired[list[str]]
    links: NotRequired[LinksWithBounceLogsDict]
    id: NotRequired[str]
    organization: NotRequired[Any]

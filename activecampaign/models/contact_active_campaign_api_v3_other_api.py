from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_contact import LinksContact, LinksContactDict


class ContactActiveCampaignApiV3OtherApi(SdkBaseModel):
    cdate: Optional[str] = UNSET
    email: Optional[str] = UNSET
    phone: Optional[str] = UNSET
    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    orgid: Optional[str] = UNSET
    orgname: Optional[str] = UNSET
    segmentio_id: Optional[str] = UNSET
    bounced_hard: Optional[str] = UNSET
    bounced_soft: Optional[str] = UNSET
    bounced_date: Optional[str] = UNSET
    ip: Optional[str] = UNSET
    ua: Optional[str] = UNSET
    hash: Optional[str] = UNSET
    socialdata_lastcheck: Optional[str] = UNSET
    email_local: Optional[str] = UNSET
    email_domain: Optional[str] = UNSET
    sentcnt: Optional[str] = UNSET
    rating_tstamp: Optional[str] = UNSET
    gravatar: Optional[str] = UNSET
    deleted: Optional[str] = UNSET
    anonymized: Optional[str] = UNSET
    adate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    edate: Optional[str] = UNSET
    deleted_at: Optional[str] = UNSET
    created_utc_timestamp: Optional[str] = UNSET
    updated_utc_timestamp: Optional[str] = UNSET
    created_timestamp: Optional[str] = UNSET
    updated_timestamp: Optional[str] = UNSET
    created_by: Optional[str] = UNSET
    updated_by: Optional[str] = UNSET
    email_empty: bool = True
    mpp_tracking: Optional[str] = UNSET
    links: Optional[LinksContact] = UNSET
    id: Optional[str] = UNSET
    organization: Optional[Any] = UNSET


class ContactActiveCampaignApiV3OtherApiDict(TypedDict):
    cdate: NotRequired[str]
    email: NotRequired[str]
    phone: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    orgid: NotRequired[str]
    orgname: NotRequired[str]
    segmentio_id: NotRequired[str]
    bounced_hard: NotRequired[str]
    bounced_soft: NotRequired[str]
    bounced_date: NotRequired[str]
    ip: NotRequired[str]
    ua: NotRequired[str]
    hash: NotRequired[str]
    socialdata_lastcheck: NotRequired[str]
    email_local: NotRequired[str]
    email_domain: NotRequired[str]
    sentcnt: NotRequired[str]
    rating_tstamp: NotRequired[str]
    gravatar: NotRequired[str]
    deleted: NotRequired[str]
    anonymized: NotRequired[str]
    adate: NotRequired[str]
    udate: NotRequired[str]
    edate: NotRequired[str]
    deleted_at: NotRequired[str]
    created_utc_timestamp: NotRequired[str]
    updated_utc_timestamp: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    created_by: NotRequired[str]
    updated_by: NotRequired[str]
    email_empty: NotRequired[bool]
    mpp_tracking: NotRequired[str]
    links: NotRequired[LinksContactDict]
    id: NotRequired[str]
    organization: NotRequired[Any]

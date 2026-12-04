from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_contact_active_campaign_api_v3_fields_api import (
    LinksContactActiveCampaignApiV3FieldsApi,
    LinksContactActiveCampaignApiV3FieldsApiDict,
)


class ContactActiveCampaignApiV3FieldsApi(SdkBaseModel):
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
    anonymized: Optional[str] = UNSET
    adate: Optional[Any] = UNSET
    udate: Optional[str] = UNSET
    edate: Optional[Any] = UNSET
    deleted_at: Optional[Any] = UNSET
    created_utc_timestamp: Optional[str] = UNSET
    updated_utc_timestamp: Optional[str] = UNSET
    links: Optional[LinksContactActiveCampaignApiV3FieldsApi] = UNSET
    id: Optional[str] = UNSET
    organization: Optional[Any] = UNSET


class ContactActiveCampaignApiV3FieldsApiDict(TypedDict):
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
    anonymized: NotRequired[str]
    adate: NotRequired[Any]
    udate: NotRequired[str]
    edate: NotRequired[Any]
    deleted_at: NotRequired[Any]
    created_utc_timestamp: NotRequired[str]
    updated_utc_timestamp: NotRequired[str]
    links: NotRequired[LinksContactActiveCampaignApiV3FieldsApiDict]
    id: NotRequired[str]
    organization: NotRequired[Any]

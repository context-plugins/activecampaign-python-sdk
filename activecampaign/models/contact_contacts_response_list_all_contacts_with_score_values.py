from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_with_bounce_logs import LinksWithBounceLogs, LinksWithBounceLogsDict


class ContactContactsResponseListAllContactsWithScoreValues(SdkBaseModel):
    cdate: Optional[str] = UNSET
    email: Optional[str] = UNSET
    phone: Optional[str] = UNSET
    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    orgid: Optional[str] = UNSET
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
    udate: Optional[str] = UNSET
    deleted_at: Optional[str] = UNSET
    score_values: Optional[list[Any]] = Field(default=UNSET, alias="scoreValues")
    links: Optional[LinksWithBounceLogs] = UNSET
    id: Optional[str] = UNSET
    organization: Optional[Any] = UNSET


class ContactContactsResponseListAllContactsWithScoreValuesDict(TypedDict):
    cdate: NotRequired[str]
    email: NotRequired[str]
    phone: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    orgid: NotRequired[str]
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
    udate: NotRequired[str]
    deleted_at: NotRequired[str]
    score_values: NotRequired[list[Any]]
    links: NotRequired[LinksWithBounceLogsDict]
    id: NotRequired[str]
    organization: NotRequired[Any]

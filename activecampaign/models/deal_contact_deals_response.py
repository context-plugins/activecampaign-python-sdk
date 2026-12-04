from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal_contact_deals_response import LinksDealContactDealsResponse, LinksDealContactDealsResponseDict


class DealContactDealsResponse(SdkBaseModel):
    hash: Optional[str] = UNSET
    owner: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    organization: Optional[Any] = UNSET
    group: Optional[str] = UNSET
    stage: Optional[str] = UNSET
    title: Optional[str] = UNSET
    description: Optional[str] = UNSET
    percent: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    nexttaskid: Optional[Any] = UNSET
    value: Optional[str] = UNSET
    currency: Optional[str] = UNSET
    win_probability: Optional[Any] = Field(default=UNSET, alias="winProbability")
    win_probability_mdate: Optional[str] = Field(default=UNSET, alias="winProbabilityMdate")
    status: Optional[str] = UNSET
    activitycount: Optional[str] = UNSET
    nextdealid: Optional[str] = UNSET
    edate: Optional[Any] = UNSET
    links: Optional[LinksDealContactDealsResponse] = UNSET
    id: Optional[str] = UNSET
    is_disabled: bool = Field(default=True, alias="isDisabled")


class DealContactDealsResponseDict(TypedDict):
    hash: NotRequired[str]
    owner: NotRequired[str]
    contact: NotRequired[str]
    organization: NotRequired[Any]
    group: NotRequired[str]
    stage: NotRequired[str]
    title: NotRequired[str]
    description: NotRequired[str]
    percent: NotRequired[str]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    nexttaskid: NotRequired[Any]
    value: NotRequired[str]
    currency: NotRequired[str]
    win_probability: NotRequired[Any]
    win_probability_mdate: NotRequired[str]
    status: NotRequired[str]
    activitycount: NotRequired[str]
    nextdealid: NotRequired[str]
    edate: NotRequired[Any]
    links: NotRequired[LinksDealContactDealsResponseDict]
    id: NotRequired[str]
    is_disabled: NotRequired[bool]

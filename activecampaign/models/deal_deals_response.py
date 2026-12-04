from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_with_deal_activities import LinksWithDealActivities, LinksWithDealActivitiesDict


class DealDealsResponse(SdkBaseModel):
    owner: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    organization: Optional[str] = UNSET
    group: Optional[str] = UNSET
    stage: Optional[str] = UNSET
    title: Optional[str] = UNSET
    description: Optional[str] = UNSET
    percent: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    nextdate: Optional[Any] = UNSET
    nexttaskid: Optional[Any] = UNSET
    value: Optional[str] = UNSET
    currency: Optional[str] = UNSET
    win_probability: int = Field(default=0, alias="winProbability")
    win_probability_mdate: Optional[str] = Field(default=UNSET, alias="winProbabilityMdate")
    status: Optional[str] = UNSET
    activitycount: Optional[str] = UNSET
    nextdealid: Optional[str] = UNSET
    edate: Optional[str] = UNSET
    links: Optional[LinksWithDealActivities] = UNSET
    id: Optional[str] = UNSET
    is_disabled: bool = Field(default=True, alias="isDisabled")
    account: Optional[str] = UNSET
    customer_account: Optional[str] = Field(default=UNSET, alias="customerAccount")


class DealDealsResponseDict(TypedDict):
    owner: NotRequired[str]
    contact: NotRequired[str]
    organization: NotRequired[str]
    group: NotRequired[str]
    stage: NotRequired[str]
    title: NotRequired[str]
    description: NotRequired[str]
    percent: NotRequired[str]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    nextdate: NotRequired[Any]
    nexttaskid: NotRequired[Any]
    value: NotRequired[str]
    currency: NotRequired[str]
    win_probability: NotRequired[int]
    win_probability_mdate: NotRequired[str]
    status: NotRequired[str]
    activitycount: NotRequired[str]
    nextdealid: NotRequired[str]
    edate: NotRequired[str]
    links: NotRequired[LinksWithDealActivitiesDict]
    id: NotRequired[str]
    is_disabled: NotRequired[bool]
    account: NotRequired[str]
    customer_account: NotRequired[str]

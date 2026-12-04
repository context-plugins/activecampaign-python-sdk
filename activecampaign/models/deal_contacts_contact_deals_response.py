from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_with_deal_activities import LinksWithDealActivities, LinksWithDealActivitiesDict


class DealContactsContactDealsResponse(SdkBaseModel):
    hash: Optional[str] = UNSET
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
    nexttaskid: Optional[str] = UNSET
    value: Optional[str] = UNSET
    currency: Optional[str] = UNSET
    win_probability: Optional[Any] = Field(default=UNSET, alias="winProbability")
    win_probability_mdate: Optional[Any] = Field(default=UNSET, alias="winProbabilityMdate")
    status: Optional[str] = UNSET
    activitycount: Optional[str] = UNSET
    nextdealid: Optional[str] = UNSET
    edate: Optional[str] = UNSET
    links: Optional[LinksWithDealActivities] = UNSET
    id: Optional[str] = UNSET
    is_disabled: bool = Field(default=True, alias="isDisabled")
    next_task: Optional[Any] = Field(default=UNSET, alias="nextTask")
    account: Optional[str] = UNSET
    customer_account: Optional[str] = Field(default=UNSET, alias="customerAccount")


class DealContactsContactDealsResponseDict(TypedDict):
    hash: NotRequired[str]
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
    nexttaskid: NotRequired[str]
    value: NotRequired[str]
    currency: NotRequired[str]
    win_probability: NotRequired[Any]
    win_probability_mdate: NotRequired[Any]
    status: NotRequired[str]
    activitycount: NotRequired[str]
    nextdealid: NotRequired[str]
    edate: NotRequired[str]
    links: NotRequired[LinksWithDealActivitiesDict]
    id: NotRequired[str]
    is_disabled: NotRequired[bool]
    next_task: NotRequired[Any]
    account: NotRequired[str]
    customer_account: NotRequired[str]

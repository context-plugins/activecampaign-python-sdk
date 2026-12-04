from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal_active_campaign_api_v3_deals_api import (
    LinksDealActiveCampaignApiV3DealsApi,
    LinksDealActiveCampaignApiV3DealsApiDict,
)


class DealDealsNotesResponseUpdateADealNote(SdkBaseModel):
    activitycount: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    currency: Optional[str] = UNSET
    edate: Optional[str] = UNSET
    group: Optional[str] = UNSET
    hash: Optional[str] = UNSET
    id: Optional[str] = UNSET
    links: Optional[LinksDealActiveCampaignApiV3DealsApi] = UNSET
    mdate: Optional[str] = UNSET
    next_task: Optional[str] = Field(default=UNSET, alias="nextTask")
    nextdate: Optional[str] = UNSET
    nextdealid: Optional[str] = UNSET
    nexttaskid: Optional[str] = UNSET
    organization: Optional[Any] = UNSET
    owner: Optional[str] = UNSET
    percent: Optional[str] = UNSET
    stage: Optional[str] = UNSET
    status: Optional[str] = UNSET
    title: Optional[str] = UNSET
    value: Optional[str] = UNSET


class DealDealsNotesResponseUpdateADealNoteDict(TypedDict):
    activitycount: NotRequired[str]
    cdate: NotRequired[str]
    contact: NotRequired[str]
    currency: NotRequired[str]
    edate: NotRequired[str]
    group: NotRequired[str]
    hash: NotRequired[str]
    id: NotRequired[str]
    links: NotRequired[LinksDealActiveCampaignApiV3DealsApiDict]
    mdate: NotRequired[str]
    next_task: NotRequired[str]
    nextdate: NotRequired[str]
    nextdealid: NotRequired[str]
    nexttaskid: NotRequired[str]
    organization: NotRequired[Any]
    owner: NotRequired[str]
    percent: NotRequired[str]
    stage: NotRequired[str]
    status: NotRequired[str]
    title: NotRequired[str]
    value: NotRequired[str]

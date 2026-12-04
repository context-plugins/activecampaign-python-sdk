from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksCampaign(SdkBaseModel):
    user: Optional[str] = UNSET
    automation: Optional[str] = UNSET
    campaign_message: Optional[str] = Field(default=UNSET, alias="campaignMessage")
    links: Optional[str] = UNSET
    aggregate_revenues: Optional[str] = Field(default=UNSET, alias="aggregateRevenues")


class LinksCampaignDict(TypedDict):
    user: NotRequired[str]
    automation: NotRequired[str]
    campaign_message: NotRequired[str]
    links: NotRequired[str]
    aggregate_revenues: NotRequired[str]

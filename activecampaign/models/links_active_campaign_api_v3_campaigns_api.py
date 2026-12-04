from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3CampaignsApi(SdkBaseModel):
    user: Optional[str] = UNSET
    automation: Optional[str] = UNSET
    campaign_message: Optional[str] = Field(default=UNSET, alias="campaignMessage")
    campaign_messages: Optional[str] = Field(default=UNSET, alias="campaignMessages")
    links: Optional[str] = UNSET
    campaign_lists: Optional[str] = Field(default=UNSET, alias="campaignLists")


class LinksActiveCampaignApiV3CampaignsApiDict(TypedDict):
    user: NotRequired[str]
    automation: NotRequired[str]
    campaign_message: NotRequired[str]
    campaign_messages: NotRequired[str]
    links: NotRequired[str]
    campaign_lists: NotRequired[str]

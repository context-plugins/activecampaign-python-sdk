from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .campaign_campaigns_response import CampaignCampaignsResponse, CampaignCampaignsResponseDict


class CampaignsResponseRetrieveACampaign(SdkBaseModel):
    campaign: Optional[CampaignCampaignsResponse] = UNSET


class CampaignsResponseRetrieveACampaignDict(TypedDict):
    campaign: NotRequired[CampaignCampaignsResponseDict]

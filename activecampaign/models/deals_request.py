from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .deal_active_campaign_api_v3_deals_api import DealActiveCampaignApiV3DealsApi, DealActiveCampaignApiV3DealsApiDict


class DealsRequest(SdkBaseModel):
    deal: DealActiveCampaignApiV3DealsApi


class DealsRequestDict(TypedDict):
    deal: DealActiveCampaignApiV3DealsApiDict

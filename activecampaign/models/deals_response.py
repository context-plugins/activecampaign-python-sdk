from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_deals_response import DealDealsResponse, DealDealsResponseDict
from .meta_active_campaign_api_v3_deals_api import MetaActiveCampaignApiV3DealsApi, MetaActiveCampaignApiV3DealsApiDict


class DealsResponse(SdkBaseModel):
    deals: Optional[list[DealDealsResponse]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3DealsApi] = UNSET


class DealsResponseDict(TypedDict):
    deals: NotRequired[list[DealDealsResponseDict]]
    meta: NotRequired[MetaActiveCampaignApiV3DealsApiDict]

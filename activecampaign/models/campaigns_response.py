from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .campaign import Campaign, CampaignDict
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class CampaignsResponse(SdkBaseModel):
    campaigns: Optional[list[Campaign]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class CampaignsResponseDict(TypedDict):
    campaigns: NotRequired[list[CampaignDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

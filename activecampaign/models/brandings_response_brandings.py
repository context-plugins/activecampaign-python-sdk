from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .branding import Branding, BrandingDict
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class BrandingsResponseBrandings(SdkBaseModel):
    brandings: Optional[list[Branding]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class BrandingsResponseBrandingsDict(TypedDict):
    brandings: NotRequired[list[BrandingDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

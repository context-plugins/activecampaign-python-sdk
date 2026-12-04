from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)
from .personalization import Personalization, PersonalizationDict


class PersonalizationsResponse(SdkBaseModel):
    personalizations: Optional[list[Personalization]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class PersonalizationsResponseDict(TypedDict):
    personalizations: NotRequired[list[PersonalizationDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

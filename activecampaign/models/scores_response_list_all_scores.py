from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)
from .score import Score, ScoreDict


class ScoresResponseListAllScores(SdkBaseModel):
    scores: Optional[list[Score]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class ScoresResponseListAllScoresDict(TypedDict):
    scores: NotRequired[list[ScoreDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

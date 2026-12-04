from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automation import Automation, AutomationDict
from .meta_active_campaign_api_v3_automations_api import (
    MetaActiveCampaignApiV3AutomationsApi,
    MetaActiveCampaignApiV3AutomationsApiDict,
)


class AutomationsResponse(SdkBaseModel):
    automations: Optional[list[Automation]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AutomationsApi] = UNSET


class AutomationsResponseDict(TypedDict):
    automations: NotRequired[list[AutomationDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AutomationsApiDict]

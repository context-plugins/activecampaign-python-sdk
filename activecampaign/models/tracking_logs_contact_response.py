from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_active_campaign_api_v3_other_api import (
    ContactActiveCampaignApiV3OtherApi,
    ContactActiveCampaignApiV3OtherApiDict,
)


class TrackingLogsContactResponse(SdkBaseModel):
    contact: Optional[ContactActiveCampaignApiV3OtherApi] = UNSET


class TrackingLogsContactResponseDict(TypedDict):
    contact: NotRequired[ContactActiveCampaignApiV3OtherApiDict]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_active_campaign_api_v3_custom_objects_api import (
    SourceActiveCampaignApiV3CustomObjectsApi,
    SourceActiveCampaignApiV3CustomObjectsApiDict,
)


class ErrorActiveCampaignApiV3CustomObjectsApi(SdkBaseModel):
    title: Optional[str] = UNSET
    detail: Optional[str] = UNSET
    source: Optional[SourceActiveCampaignApiV3CustomObjectsApi] = UNSET


class ErrorActiveCampaignApiV3CustomObjectsApiDict(TypedDict):
    title: NotRequired[str]
    detail: NotRequired[str]
    source: NotRequired[SourceActiveCampaignApiV3CustomObjectsApiDict]

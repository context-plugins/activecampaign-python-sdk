from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_active_campaign_api_v3_tags_api import TagActiveCampaignApiV3TagsApi, TagActiveCampaignApiV3TagsApiDict


class TagsRequest(SdkBaseModel):
    tag: Optional[TagActiveCampaignApiV3TagsApi] = UNSET


class TagsRequestDict(TypedDict):
    tag: NotRequired[TagActiveCampaignApiV3TagsApiDict]

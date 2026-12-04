from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)
from .tag_tags_response import TagTagsResponse, TagTagsResponseDict


class TagsResponseRetrieveAllTags(SdkBaseModel):
    tags: Optional[list[TagTagsResponse]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class TagsResponseRetrieveAllTagsDict(TypedDict):
    tags: NotRequired[list[TagTagsResponseDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

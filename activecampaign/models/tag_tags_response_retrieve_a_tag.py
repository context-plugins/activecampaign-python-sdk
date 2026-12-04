from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_tags_api import LinksActiveCampaignApiV3TagsApi, LinksActiveCampaignApiV3TagsApiDict


class TagTagsResponseRetrieveATag(SdkBaseModel):
    tag_type: Optional[str] = Field(default=UNSET, alias="tagType")
    tag: Optional[str] = UNSET
    description: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    subscriber_count: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3TagsApi] = UNSET
    id: Optional[str] = UNSET


class TagTagsResponseRetrieveATagDict(TypedDict):
    tag_type: NotRequired[str]
    tag: NotRequired[str]
    description: NotRequired[str]
    cdate: NotRequired[str]
    subscriber_count: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3TagsApiDict]
    id: NotRequired[str]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_lists_api import (
    LinksActiveCampaignApiV3ListsApi,
    LinksActiveCampaignApiV3ListsApiDict,
)


class ListListsResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    stringid: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3ListsApi] = UNSET
    id: Optional[str] = UNSET


class ListListsResponseDict(TypedDict):
    name: NotRequired[str]
    stringid: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3ListsApiDict]
    id: NotRequired[str]

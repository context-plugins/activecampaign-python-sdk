from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_with_userid import ListWithUserid, ListWithUseridDict
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class ListsResponseRetrieveAllLists(SdkBaseModel):
    lists: Optional[list[ListWithUserid]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class ListsResponseRetrieveAllListsDict(TypedDict):
    lists: NotRequired[list[ListWithUseridDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

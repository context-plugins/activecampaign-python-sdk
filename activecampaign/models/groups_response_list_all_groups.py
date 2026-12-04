from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_with_p_admin import GroupWithPAdmin, GroupWithPAdminDict
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class GroupsResponseListAllGroups(SdkBaseModel):
    groups: Optional[list[GroupWithPAdmin]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class GroupsResponseListAllGroupsDict(TypedDict):
    groups: NotRequired[list[GroupWithPAdminDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

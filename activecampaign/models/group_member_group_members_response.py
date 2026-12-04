from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_groups_api import (
    LinksActiveCampaignApiV3GroupsApi,
    LinksActiveCampaignApiV3GroupsApiDict,
)


class GroupMemberGroupMembersResponse(SdkBaseModel):
    id: int = 0
    group_id: int = 0
    rel_id: int = 0
    ordernum: int = 0
    created_by: int = 0
    updated_by: int = 0
    links: Optional[LinksActiveCampaignApiV3GroupsApi] = UNSET


class GroupMemberGroupMembersResponseDict(TypedDict):
    id: NotRequired[int]
    group_id: NotRequired[int]
    rel_id: NotRequired[int]
    ordernum: NotRequired[int]
    created_by: NotRequired[int]
    updated_by: NotRequired[int]
    links: NotRequired[LinksActiveCampaignApiV3GroupsApiDict]

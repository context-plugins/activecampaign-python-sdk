from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_groups_request import GroupGroupsRequest, GroupGroupsRequestDict


class GroupsRequestUpdateAGroup(SdkBaseModel):
    group: Optional[GroupGroupsRequest] = UNSET


class GroupsRequestUpdateAGroupDict(TypedDict):
    group: NotRequired[GroupGroupsRequestDict]

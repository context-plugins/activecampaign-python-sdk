from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_groups_response import GroupGroupsResponse, GroupGroupsResponseDict


class GroupsResponse(SdkBaseModel):
    group: Optional[GroupGroupsResponse] = UNSET


class GroupsResponseDict(TypedDict):
    group: NotRequired[GroupGroupsResponseDict]

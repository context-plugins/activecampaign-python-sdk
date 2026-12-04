from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_groups_response_update_a_group import GroupGroupsResponseUpdateAGroup, GroupGroupsResponseUpdateAGroupDict


class GroupsResponseUpdateAGroup(SdkBaseModel):
    group: Optional[GroupGroupsResponseUpdateAGroup] = UNSET


class GroupsResponseUpdateAGroupDict(TypedDict):
    group: NotRequired[GroupGroupsResponseUpdateAGroupDict]

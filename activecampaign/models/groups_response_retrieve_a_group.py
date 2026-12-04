from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_with_p_admin import GroupWithPAdmin, GroupWithPAdminDict


class GroupsResponseRetrieveAGroup(SdkBaseModel):
    group: Optional[GroupWithPAdmin] = UNSET


class GroupsResponseRetrieveAGroupDict(TypedDict):
    group: NotRequired[GroupWithPAdminDict]

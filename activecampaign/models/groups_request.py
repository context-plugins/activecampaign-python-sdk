from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group import Group, GroupDict


class GroupsRequest(SdkBaseModel):
    group: Optional[Group] = UNSET


class GroupsRequestDict(TypedDict):
    group: NotRequired[GroupDict]

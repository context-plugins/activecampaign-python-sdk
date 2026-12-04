from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_member import GroupMember, GroupMemberDict


class GroupMembersRequest(SdkBaseModel):
    group_member: Optional[GroupMember] = Field(default=UNSET, alias="groupMember")


class GroupMembersRequestDict(TypedDict):
    group_member: NotRequired[GroupMemberDict]

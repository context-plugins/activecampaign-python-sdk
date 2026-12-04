from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_member_group_members_response import GroupMemberGroupMembersResponse, GroupMemberGroupMembersResponseDict


class GroupMembersResponse(SdkBaseModel):
    group_member: Optional[GroupMemberGroupMembersResponse] = Field(default=UNSET, alias="groupMember")


class GroupMembersResponseDict(TypedDict):
    group_member: NotRequired[GroupMemberGroupMembersResponseDict]

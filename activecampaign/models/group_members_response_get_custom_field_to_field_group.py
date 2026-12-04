from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_member_group_members_response_get_custom_field_to_field_group import (
    GroupMemberGroupMembersResponseGetCustomFieldToFieldGroup,
    GroupMemberGroupMembersResponseGetCustomFieldToFieldGroupDict,
)


class GroupMembersResponseGetCustomFieldToFieldGroup(SdkBaseModel):
    group_member: Optional[GroupMemberGroupMembersResponseGetCustomFieldToFieldGroup] = Field(
        default=UNSET, alias="groupMember"
    )


class GroupMembersResponseGetCustomFieldToFieldGroupDict(TypedDict):
    group_member: NotRequired[GroupMemberGroupMembersResponseGetCustomFieldToFieldGroupDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_definition import GroupDefinition, GroupDefinitionDict


class GroupMembersResponseGetAllCustomFieldGroups(SdkBaseModel):
    group_definitions: Optional[list[GroupDefinition]] = Field(default=UNSET, alias="groupDefinitions")


class GroupMembersResponseGetAllCustomFieldGroupsDict(TypedDict):
    group_definitions: NotRequired[list[GroupDefinitionDict]]

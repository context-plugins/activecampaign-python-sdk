from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksGroup(SdkBaseModel):
    user_groups: Optional[str] = Field(default=UNSET, alias="userGroups")
    group_limit: Optional[str] = Field(default=UNSET, alias="groupLimit")
    deal_group_groups: Optional[str] = Field(default=UNSET, alias="dealGroupGroups")
    list_groups: Optional[str] = Field(default=UNSET, alias="listGroups")
    address_groups: Optional[str] = Field(default=UNSET, alias="addressGroups")
    automation_groups: Optional[str] = Field(default=UNSET, alias="automationGroups")


class LinksGroupDict(TypedDict):
    user_groups: NotRequired[str]
    group_limit: NotRequired[str]
    deal_group_groups: NotRequired[str]
    list_groups: NotRequired[str]
    address_groups: NotRequired[str]
    automation_groups: NotRequired[str]

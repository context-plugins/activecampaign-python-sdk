from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksGroupDefinition(SdkBaseModel):
    group_members: Optional[str] = Field(default=UNSET, alias="groupMembers")
    group_type: Optional[str] = Field(default=UNSET, alias="groupType")


class LinksGroupDefinitionDict(TypedDict):
    group_members: NotRequired[str]
    group_type: NotRequired[str]

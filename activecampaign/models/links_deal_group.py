from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksDealGroup(SdkBaseModel):
    deal_group_groups: Optional[str] = Field(default=UNSET, alias="dealGroupGroups")
    deal_group_users: Optional[str] = Field(default=UNSET, alias="dealGroupUsers")
    stages: Optional[str] = UNSET


class LinksDealGroupDict(TypedDict):
    deal_group_groups: NotRequired[str]
    deal_group_users: NotRequired[str]
    stages: NotRequired[str]

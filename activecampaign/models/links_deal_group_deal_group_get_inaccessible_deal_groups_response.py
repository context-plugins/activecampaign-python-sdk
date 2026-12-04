from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksDealGroupDealGroupGetInaccessibleDealGroupsResponse(SdkBaseModel):
    stages: Optional[str] = UNSET
    deal_group_users: Optional[str] = Field(default=UNSET, alias="dealGroupUsers")
    deal_group_groups: Optional[str] = Field(default=UNSET, alias="dealGroupGroups")
    win_probability_features: Optional[str] = Field(default=UNSET, alias="winProbabilityFeatures")


class LinksDealGroupDealGroupGetInaccessibleDealGroupsResponseDict(TypedDict):
    stages: NotRequired[str]
    deal_group_users: NotRequired[str]
    deal_group_groups: NotRequired[str]
    win_probability_features: NotRequired[str]

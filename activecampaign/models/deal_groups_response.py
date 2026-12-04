from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_group_deal_groups_response import DealGroupDealGroupsResponse, DealGroupDealGroupsResponseDict
from .deal_group_user import DealGroupUser, DealGroupUserDict
from .deal_stage import DealStage, DealStageDict


class DealGroupsResponse(SdkBaseModel):
    deal_group: Optional[DealGroupDealGroupsResponse] = Field(default=UNSET, alias="dealGroup")
    deal_group_groups: Optional[list[Any]] = Field(default=UNSET, alias="dealGroupGroups")
    deal_group_users: Optional[list[DealGroupUser]] = Field(default=UNSET, alias="dealGroupUsers")
    deal_stages: Optional[list[DealStage]] = Field(default=UNSET, alias="dealStages")


class DealGroupsResponseDict(TypedDict):
    deal_group: NotRequired[DealGroupDealGroupsResponseDict]
    deal_group_groups: NotRequired[list[Any]]
    deal_group_users: NotRequired[list[DealGroupUserDict]]
    deal_stages: NotRequired[list[DealStageDict]]

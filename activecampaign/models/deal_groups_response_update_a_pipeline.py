from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_group_deal_groups_response_update_a_pipeline import (
    DealGroupDealGroupsResponseUpdateAPipeline,
    DealGroupDealGroupsResponseUpdateAPipelineDict,
)
from .deal_group_user import DealGroupUser, DealGroupUserDict


class DealGroupsResponseUpdateAPipeline(SdkBaseModel):
    deal_group: Optional[DealGroupDealGroupsResponseUpdateAPipeline] = Field(default=UNSET, alias="dealGroup")
    deal_group_groups: Optional[list[Any]] = Field(default=UNSET, alias="dealGroupGroups")
    deal_group_users: Optional[list[DealGroupUser]] = Field(default=UNSET, alias="dealGroupUsers")


class DealGroupsResponseUpdateAPipelineDict(TypedDict):
    deal_group: NotRequired[DealGroupDealGroupsResponseUpdateAPipelineDict]
    deal_group_groups: NotRequired[list[Any]]
    deal_group_users: NotRequired[list[DealGroupUserDict]]

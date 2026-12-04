from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_group_deal_groups_request import DealGroupDealGroupsRequest, DealGroupDealGroupsRequestDict


class DealGroupsRequestUpdateAPipeline(SdkBaseModel):
    deal_group: Optional[DealGroupDealGroupsRequest] = Field(default=UNSET, alias="dealGroup")


class DealGroupsRequestUpdateAPipelineDict(TypedDict):
    deal_group: NotRequired[DealGroupDealGroupsRequestDict]

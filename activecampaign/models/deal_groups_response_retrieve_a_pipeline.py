from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_group_with_cdate import DealGroupWithCdate, DealGroupWithCdateDict
from .deal_stage import DealStage, DealStageDict


class DealGroupsResponseRetrieveAPipeline(SdkBaseModel):
    deal_group: Optional[DealGroupWithCdate] = Field(default=UNSET, alias="dealGroup")
    deal_stages: Optional[list[DealStage]] = Field(default=UNSET, alias="dealStages")


class DealGroupsResponseRetrieveAPipelineDict(TypedDict):
    deal_group: NotRequired[DealGroupWithCdateDict]
    deal_stages: NotRequired[list[DealStageDict]]

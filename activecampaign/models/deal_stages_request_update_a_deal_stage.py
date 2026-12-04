from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_stage_deal_stages_request_update_a_deal_stage import (
    DealStageDealStagesRequestUpdateADealStage,
    DealStageDealStagesRequestUpdateADealStageDict,
)


class DealStagesRequestUpdateADealStage(SdkBaseModel):
    deal_stage: Optional[DealStageDealStagesRequestUpdateADealStage] = Field(default=UNSET, alias="dealStage")


class DealStagesRequestUpdateADealStageDict(TypedDict):
    deal_stage: NotRequired[DealStageDealStagesRequestUpdateADealStageDict]

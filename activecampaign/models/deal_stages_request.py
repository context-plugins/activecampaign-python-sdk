from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_stage_deal_stages_request import DealStageDealStagesRequest, DealStageDealStagesRequestDict


class DealStagesRequest(SdkBaseModel):
    deal_stage: Optional[DealStageDealStagesRequest] = Field(default=UNSET, alias="dealStage")


class DealStagesRequestDict(TypedDict):
    deal_stage: NotRequired[DealStageDealStagesRequestDict]

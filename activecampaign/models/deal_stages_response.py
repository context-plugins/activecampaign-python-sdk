from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_stage_deal_stages_response import DealStageDealStagesResponse, DealStageDealStagesResponseDict


class DealStagesResponse(SdkBaseModel):
    deal_stage: Optional[DealStageDealStagesResponse] = Field(default=UNSET, alias="dealStage")


class DealStagesResponseDict(TypedDict):
    deal_stage: NotRequired[DealStageDealStagesResponseDict]

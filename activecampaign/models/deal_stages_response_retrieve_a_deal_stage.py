from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_stage_with_cdate_as_string import DealStageWithCdateAsString, DealStageWithCdateAsStringDict


class DealStagesResponseRetrieveADealStage(SdkBaseModel):
    deal_stage: Optional[DealStageWithCdateAsString] = Field(default=UNSET, alias="dealStage")


class DealStagesResponseRetrieveADealStageDict(TypedDict):
    deal_stage: NotRequired[DealStageWithCdateAsStringDict]

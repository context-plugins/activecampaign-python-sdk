from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_stage_with_cdate_as_string import DealStageWithCdateAsString, DealStageWithCdateAsStringDict
from .meta_without_currencies import MetaWithoutCurrencies, MetaWithoutCurrenciesDict


class DealStagesResponseListAllDealStages(SdkBaseModel):
    deal_stages: Optional[list[DealStageWithCdateAsString]] = Field(default=UNSET, alias="dealStages")
    meta: Optional[MetaWithoutCurrencies] = UNSET


class DealStagesResponseListAllDealStagesDict(TypedDict):
    deal_stages: NotRequired[list[DealStageWithCdateAsStringDict]]
    meta: NotRequired[MetaWithoutCurrenciesDict]

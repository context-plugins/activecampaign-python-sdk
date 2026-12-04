from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_deal_stages_deals422_error import ErrorDealStagesDeals422Error, ErrorDealStagesDeals422ErrorDict


class DealStagesDeals422ErrorMoveDealsToAnotherDealStage(SdkBaseModel):
    errors: Optional[list[ErrorDealStagesDeals422Error]] = UNSET


class DealStagesDeals422ErrorMoveDealsToAnotherDealStageDict(TypedDict):
    errors: NotRequired[list[ErrorDealStagesDeals422ErrorDict]]

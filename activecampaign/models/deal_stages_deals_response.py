from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_deal_stages_deals_response import DealDealStagesDealsResponse, DealDealStagesDealsResponseDict


class DealStagesDealsResponse(SdkBaseModel):
    deals: Optional[list[DealDealStagesDealsResponse]] = UNSET


class DealStagesDealsResponseDict(TypedDict):
    deals: NotRequired[list[DealDealStagesDealsResponseDict]]

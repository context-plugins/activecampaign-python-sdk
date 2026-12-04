from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_deal_stages_deals_request import DealDealStagesDealsRequest, DealDealStagesDealsRequestDict


class DealStagesDealsRequest(SdkBaseModel):
    deal: Optional[DealDealStagesDealsRequest] = UNSET


class DealStagesDealsRequestDict(TypedDict):
    deal: NotRequired[DealDealStagesDealsRequestDict]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_deals_request import DealDealsRequest, DealDealsRequestDict


class DealsRequestUpdateADealNew(SdkBaseModel):
    deal: Optional[DealDealsRequest] = UNSET


class DealsRequestUpdateADealNewDict(TypedDict):
    deal: NotRequired[DealDealsRequestDict]

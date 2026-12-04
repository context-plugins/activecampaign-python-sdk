from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_deals_response_retrieve_a_deal import DealDealsResponseRetrieveADeal, DealDealsResponseRetrieveADealDict


class DealsResponseRetrieveADeal(SdkBaseModel):
    deal: Optional[DealDealsResponseRetrieveADeal] = UNSET


class DealsResponseRetrieveADealDict(TypedDict):
    deal: NotRequired[DealDealsResponseRetrieveADealDict]

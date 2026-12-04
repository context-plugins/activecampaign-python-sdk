from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_deals_bulk_update_request import DealDealsBulkUpdateRequest, DealDealsBulkUpdateRequestDict


class DealsBulkUpdateRequest(SdkBaseModel):
    deals: Optional[list[DealDealsBulkUpdateRequest]] = UNSET


class DealsBulkUpdateRequestDict(TypedDict):
    deals: NotRequired[list[DealDealsBulkUpdateRequestDict]]

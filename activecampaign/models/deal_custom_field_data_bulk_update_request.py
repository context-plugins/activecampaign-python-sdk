from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .array_deal_custom_field_data_bulk_update_request import (
    ArrayDealCustomFieldDataBulkUpdateRequest,
    ArrayDealCustomFieldDataBulkUpdateRequestDict,
)


class DealCustomFieldDataBulkUpdateRequest(SdkBaseModel):
    array: Optional[ArrayDealCustomFieldDataBulkUpdateRequest] = UNSET


class DealCustomFieldDataBulkUpdateRequestDict(TypedDict):
    array: NotRequired[ArrayDealCustomFieldDataBulkUpdateRequestDict]

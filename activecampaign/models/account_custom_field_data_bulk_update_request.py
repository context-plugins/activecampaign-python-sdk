from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .array_account_custom_field_data_bulk_update_request import (
    ArrayAccountCustomFieldDataBulkUpdateRequest,
    ArrayAccountCustomFieldDataBulkUpdateRequestDict,
)


class AccountCustomFieldDataBulkUpdateRequest(SdkBaseModel):
    array: Optional[ArrayAccountCustomFieldDataBulkUpdateRequest] = UNSET


class AccountCustomFieldDataBulkUpdateRequestDict(TypedDict):
    array: NotRequired[ArrayAccountCustomFieldDataBulkUpdateRequestDict]

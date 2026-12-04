from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_deal_custom_field_data_response import (
    ErrorDealCustomFieldDataResponse,
    ErrorDealCustomFieldDataResponseDict,
)


class DealCustomFieldDataResponseCreateCustomDealFieldValue(SdkBaseModel):
    errors: Optional[list[ErrorDealCustomFieldDataResponse]] = UNSET


class DealCustomFieldDataResponseCreateCustomDealFieldValueDict(TypedDict):
    errors: NotRequired[list[ErrorDealCustomFieldDataResponseDict]]

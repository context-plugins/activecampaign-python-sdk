from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_custom_field_datum_deal_custom_field_data_response import (
    DealCustomFieldDatumDealCustomFieldDataResponse,
    DealCustomFieldDatumDealCustomFieldDataResponseDict,
)


class DealCustomFieldDataResponseListAllCustomFielddataFieldValues(SdkBaseModel):
    deal_custom_field_data: Optional[list[DealCustomFieldDatumDealCustomFieldDataResponse]] = Field(
        default=UNSET, alias="dealCustomFieldData"
    )


class DealCustomFieldDataResponseListAllCustomFielddataFieldValuesDict(TypedDict):
    deal_custom_field_data: NotRequired[list[DealCustomFieldDatumDealCustomFieldDataResponseDict]]

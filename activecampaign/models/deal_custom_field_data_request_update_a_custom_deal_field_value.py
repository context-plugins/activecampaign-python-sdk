from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_custom_field_datum_deal_custom_field_data_request import (
    DealCustomFieldDatumDealCustomFieldDataRequest,
    DealCustomFieldDatumDealCustomFieldDataRequestDict,
)


class DealCustomFieldDataRequestUpdateACustomDealFieldValue(SdkBaseModel):
    deal_custom_field_datum: Optional[DealCustomFieldDatumDealCustomFieldDataRequest] = Field(
        default=UNSET, alias="dealCustomFieldDatum"
    )


class DealCustomFieldDataRequestUpdateACustomDealFieldValueDict(TypedDict):
    deal_custom_field_datum: NotRequired[DealCustomFieldDatumDealCustomFieldDataRequestDict]

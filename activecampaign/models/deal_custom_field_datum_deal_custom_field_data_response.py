from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal_custom_field_datum import LinksDealCustomFieldDatum, LinksDealCustomFieldDatumDict


class DealCustomFieldDatumDealCustomFieldDataResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    deal_custom_field_metum_id: int = Field(default=0, alias="dealCustomFieldMetumId")
    deal_id: int = Field(default=0, alias="dealId")
    custom_field_id: int = Field(default=0, alias="customFieldId")
    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    updated_timestamp: Optional[str] = Field(default=UNSET, alias="updatedTimestamp")
    field_value: Optional[str] = Field(default=UNSET, alias="fieldValue")
    links: Optional[LinksDealCustomFieldDatum] = UNSET


class DealCustomFieldDatumDealCustomFieldDataResponseDict(TypedDict):
    id: NotRequired[str]
    deal_custom_field_metum_id: NotRequired[int]
    deal_id: NotRequired[int]
    custom_field_id: NotRequired[int]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    field_value: NotRequired[str]
    links: NotRequired[LinksDealCustomFieldDatumDict]

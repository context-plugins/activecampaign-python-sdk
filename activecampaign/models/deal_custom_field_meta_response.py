from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_custom_field_metum_deal_custom_field_meta_response import (
    DealCustomFieldMetumDealCustomFieldMetaResponse,
    DealCustomFieldMetumDealCustomFieldMetaResponseDict,
)


class DealCustomFieldMetaResponse(SdkBaseModel):
    deal_custom_field_metum: Optional[DealCustomFieldMetumDealCustomFieldMetaResponse] = Field(
        default=UNSET, alias="dealCustomFieldMetum"
    )


class DealCustomFieldMetaResponseDict(TypedDict):
    deal_custom_field_metum: NotRequired[DealCustomFieldMetumDealCustomFieldMetaResponseDict]

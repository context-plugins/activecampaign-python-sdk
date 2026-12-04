from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_custom_field_metum_deal_custom_field_meta_request import (
    DealCustomFieldMetumDealCustomFieldMetaRequest,
    DealCustomFieldMetumDealCustomFieldMetaRequestDict,
)


class DealCustomFieldMetaRequestUpdateACustomDealFieldMeta(SdkBaseModel):
    deal_custom_field_metum: Optional[DealCustomFieldMetumDealCustomFieldMetaRequest] = Field(
        default=UNSET, alias="dealCustomFieldMetum"
    )


class DealCustomFieldMetaRequestUpdateACustomDealFieldMetaDict(TypedDict):
    deal_custom_field_metum: NotRequired[DealCustomFieldMetumDealCustomFieldMetaRequestDict]

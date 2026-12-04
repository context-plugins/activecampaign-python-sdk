from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_custom_field_metum_deal_custom_field_meta_response_retrieve_all_custom_deal_field_meta import (
    DealCustomFieldMetumDealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta,
    DealCustomFieldMetumDealCustomFieldMetaResponseRetrieveAllCustomDealFieldMetaDict,
)


class DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta(SdkBaseModel):
    deal_custom_field_meta: Optional[
        list[DealCustomFieldMetumDealCustomFieldMetaResponseRetrieveAllCustomDealFieldMeta]
    ] = Field(default=UNSET, alias="dealCustomFieldMeta")


class DealCustomFieldMetaResponseRetrieveAllCustomDealFieldMetaDict(TypedDict):
    deal_custom_field_meta: NotRequired[
        list[DealCustomFieldMetumDealCustomFieldMetaResponseRetrieveAllCustomDealFieldMetaDict]
    ]

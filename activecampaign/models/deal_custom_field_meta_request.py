from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_custom_field_metum import DealCustomFieldMetum, DealCustomFieldMetumDict


class DealCustomFieldMetaRequest(SdkBaseModel):
    deal_custom_field_metum: Optional[DealCustomFieldMetum] = Field(default=UNSET, alias="dealCustomFieldMetum")


class DealCustomFieldMetaRequestDict(TypedDict):
    deal_custom_field_metum: NotRequired[DealCustomFieldMetumDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_custom_field_datum import DealCustomFieldDatum, DealCustomFieldDatumDict


class DealCustomFieldDataRequest(SdkBaseModel):
    deal_custom_field_datum: Optional[DealCustomFieldDatum] = Field(default=UNSET, alias="dealCustomFieldDatum")


class DealCustomFieldDataRequestDict(TypedDict):
    deal_custom_field_datum: NotRequired[DealCustomFieldDatumDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksDealCustomFieldDatum(SdkBaseModel):
    deal: Optional[str] = UNSET
    deal_custom_field_metum: Optional[str] = Field(default=UNSET, alias="dealCustomFieldMetum")


class LinksDealCustomFieldDatumDict(TypedDict):
    deal: NotRequired[str]
    deal_custom_field_metum: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksDealCustomFieldMetum(SdkBaseModel):
    deal_custom_field_data: Optional[str] = Field(default=UNSET, alias="dealCustomFieldData")


class LinksDealCustomFieldMetumDict(TypedDict):
    deal_custom_field_data: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealCustomFieldDatumDealCustomFieldDataRequest(SdkBaseModel):
    field_value: Optional[str] = Field(default=UNSET, alias="fieldValue")
    """Values for text"""

    field_currency: str = Field(default="Default Currency for Field", alias="fieldCurrency")
    """Currency code for the ``currency`` value"""


class DealCustomFieldDatumDealCustomFieldDataRequestDict(TypedDict):
    field_value: NotRequired[str]
    field_currency: NotRequired[str]

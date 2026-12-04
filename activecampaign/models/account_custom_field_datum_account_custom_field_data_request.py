from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountCustomFieldDatumAccountCustomFieldDataRequest(SdkBaseModel):
    field_value: Optional[str] = Field(default=UNSET, alias="fieldValue")
    """Values for text"""

    field_currency: str = Field(default="Default Currency for Field", alias="fieldCurrency")
    """Currency code for the ``currency`` value"""


class AccountCustomFieldDatumAccountCustomFieldDataRequestDict(TypedDict):
    field_value: NotRequired[str]
    field_currency: NotRequired[str]

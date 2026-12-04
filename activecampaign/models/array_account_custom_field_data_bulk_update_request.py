from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ArrayAccountCustomFieldDataBulkUpdateRequest(SdkBaseModel):
    id: int
    """ID of the dealCustomFieldData to update"""

    field_value: str = Field(alias="fieldValue")
    """Values for the field. (For currency field only, this needs to be in cents: eg, 10050 = 100.5)"""

    field_currency: Optional[str] = Field(default=UNSET, alias="fieldCurrency")
    """Currency code for the money value"""


class ArrayAccountCustomFieldDataBulkUpdateRequestDict(TypedDict):
    id: int
    field_value: str
    field_currency: NotRequired[str]

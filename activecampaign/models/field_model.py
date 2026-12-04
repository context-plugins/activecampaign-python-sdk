from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldModel(SdkBaseModel):
    custom_field_id: int = Field(alias="customFieldId")
    """Field ID, ID of the Custom Field Meta Data"""

    field_value: str = Field(alias="fieldValue")
    """Updated field value. For ``currency`` field, this needs to be in cents not dollars (or 100 x Base Unit)."""

    field_currency: Optional[str] = Field(default=UNSET, alias="fieldCurrency")
    """Required only for the ``currency`` field type. The three letter currency code for the currency value"""


class FieldModelDict(TypedDict):
    custom_field_id: int
    field_value: str
    field_currency: NotRequired[str]

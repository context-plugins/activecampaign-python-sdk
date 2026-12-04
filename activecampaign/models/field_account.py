from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldAccount(SdkBaseModel):
    custom_field_id: int = Field(default=0, alias="customFieldId")
    field_value: Optional[str] = Field(default=UNSET, alias="fieldValue")
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")


class FieldAccountDict(TypedDict):
    custom_field_id: NotRequired[int]
    field_value: NotRequired[str]
    account_id: NotRequired[str]

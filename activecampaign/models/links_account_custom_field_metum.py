from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksAccountCustomFieldMetum(SdkBaseModel):
    account_custom_field_data: Optional[str] = Field(default=UNSET, alias="accountCustomFieldData")


class LinksAccountCustomFieldMetumDict(TypedDict):
    account_custom_field_data: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksAccountCustomFieldDatum(SdkBaseModel):
    account: Optional[str] = UNSET
    account_custom_field_metum: Optional[str] = Field(default=UNSET, alias="accountCustomFieldMetum")


class LinksAccountCustomFieldDatumDict(TypedDict):
    account: NotRequired[str]
    account_custom_field_metum: NotRequired[str]

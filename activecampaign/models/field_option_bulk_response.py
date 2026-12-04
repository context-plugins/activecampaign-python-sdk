from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_option import FieldOption, FieldOptionDict


class FieldOptionBulkResponse(SdkBaseModel):
    field_options: Optional[list[FieldOption]] = Field(default=UNSET, alias="fieldOptions")


class FieldOptionBulkResponseDict(TypedDict):
    field_options: NotRequired[list[FieldOptionDict]]

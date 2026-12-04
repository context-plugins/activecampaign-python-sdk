from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_fields_response_update_a_field import FieldFieldsResponseUpdateAField, FieldFieldsResponseUpdateAFieldDict


class FieldsResponseUpdateAField(SdkBaseModel):
    field: Optional[FieldFieldsResponseUpdateAField] = UNSET


class FieldsResponseUpdateAFieldDict(TypedDict):
    field: NotRequired[FieldFieldsResponseUpdateAFieldDict]

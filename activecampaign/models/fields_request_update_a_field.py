from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_fields_request import FieldFieldsRequest, FieldFieldsRequestDict


class FieldsRequestUpdateAField(SdkBaseModel):
    field: Optional[FieldFieldsRequest] = UNSET


class FieldsRequestUpdateAFieldDict(TypedDict):
    field: NotRequired[FieldFieldsRequestDict]

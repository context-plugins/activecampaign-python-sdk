from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_value_field_values_response_retrieve_a_fieldvalues import (
    FieldValueFieldValuesResponseRetrieveAFieldvalues,
    FieldValueFieldValuesResponseRetrieveAFieldvaluesDict,
)


class FieldValuesResponseRetrieveAFieldvalues(SdkBaseModel):
    field_value: Optional[FieldValueFieldValuesResponseRetrieveAFieldvalues] = Field(default=UNSET, alias="fieldValue")


class FieldValuesResponseRetrieveAFieldvaluesDict(TypedDict):
    field_value: NotRequired[FieldValueFieldValuesResponseRetrieveAFieldvaluesDict]

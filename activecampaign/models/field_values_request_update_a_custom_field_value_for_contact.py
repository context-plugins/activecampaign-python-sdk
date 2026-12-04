from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_value_field_values_request import FieldValueFieldValuesRequest, FieldValueFieldValuesRequestDict


class FieldValuesRequestUpdateACustomFieldValueForContact(SdkBaseModel):
    field_value: Optional[FieldValueFieldValuesRequest] = Field(default=UNSET, alias="fieldValue")
    use_defaults: bool = Field(default=False, alias="useDefaults")
    """If true, this will populate the missing required fields for this contact with default values"""


class FieldValuesRequestUpdateACustomFieldValueForContactDict(TypedDict):
    field_value: NotRequired[FieldValueFieldValuesRequestDict]
    use_defaults: NotRequired[bool]

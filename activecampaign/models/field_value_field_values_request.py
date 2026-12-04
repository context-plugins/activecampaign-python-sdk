from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FieldValueFieldValuesRequest(SdkBaseModel):
    contact: str
    """ID of the contact whose field value you're updating"""

    field: str
    """ID of the custom field whose value you're updating for the contact"""

    value: str
    """Value for the field that you're updating"""


class FieldValueFieldValuesRequestDict(TypedDict):
    contact: str
    field: str
    value: str

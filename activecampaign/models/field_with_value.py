from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldWithValue(SdkBaseModel):
    id: Optional[str] = UNSET
    """id of the field"""

    value: Optional[str] = UNSET
    """Data type, appropriate for the field"""


class FieldWithValueDict(TypedDict):
    id: NotRequired[str]
    value: NotRequired[str]

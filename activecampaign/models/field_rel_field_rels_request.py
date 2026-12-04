from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class FieldRelFieldRelsRequest(SdkBaseModel):
    field: int = 8
    """ID of the field to create the relationship"""

    relid: int = 2
    """ID of the list to create the relationship (0 makes the field available on all lists)"""


class FieldRelFieldRelsRequestDict(TypedDict):
    field: NotRequired[int]
    relid: NotRequired[int]

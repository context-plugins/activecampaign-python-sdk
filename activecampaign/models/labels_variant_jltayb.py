from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LabelsVariantJltayb(SdkBaseModel):
    singular: Optional[str] = UNSET
    """human-readable singular name"""

    plural: Optional[str] = UNSET
    """human-readable plural name"""


class LabelsVariantJltaybDict(TypedDict):
    singular: NotRequired[str]
    plural: NotRequired[str]

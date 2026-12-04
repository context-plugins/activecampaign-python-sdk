from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Labels(SdkBaseModel):
    singular: Optional[str] = UNSET
    plural: Optional[str] = UNSET


class LabelsDict(TypedDict):
    singular: NotRequired[str]
    plural: NotRequired[str]

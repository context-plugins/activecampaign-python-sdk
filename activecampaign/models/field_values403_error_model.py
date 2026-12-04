from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldValues403ErrorModel(SdkBaseModel):
    message: Optional[str] = UNSET


class FieldValues403ErrorModelDict(TypedDict):
    message: NotRequired[str]

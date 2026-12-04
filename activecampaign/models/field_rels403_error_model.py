from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldRels403ErrorModel(SdkBaseModel):
    message: Optional[str] = UNSET


class FieldRels403ErrorModelDict(TypedDict):
    message: NotRequired[str]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldWithValueWithValueAsNumber(SdkBaseModel):
    id: Optional[str] = UNSET
    value: int = 0


class FieldWithValueWithValueAsNumberDict(TypedDict):
    id: NotRequired[str]
    value: NotRequired[int]

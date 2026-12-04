from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorSourceDo(SdkBaseModel):
    pointer: Optional[str] = UNSET


class ErrorSourceDoDict(TypedDict):
    pointer: NotRequired[str]

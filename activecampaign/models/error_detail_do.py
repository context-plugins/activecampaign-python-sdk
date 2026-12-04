from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_source_do import ErrorSourceDo, ErrorSourceDoDict


class ErrorDetailDo(SdkBaseModel):
    code: Optional[str] = UNSET
    detail: Optional[str] = UNSET
    source: Optional[ErrorSourceDo] = UNSET
    status: Optional[str] = UNSET
    title: Optional[str] = UNSET


class ErrorDetailDoDict(TypedDict):
    code: NotRequired[str]
    detail: NotRequired[str]
    source: NotRequired[ErrorSourceDoDict]
    status: NotRequired[str]
    title: NotRequired[str]

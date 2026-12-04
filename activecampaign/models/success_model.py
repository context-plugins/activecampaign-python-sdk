from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuccessModel(SdkBaseModel):
    url: Optional[str] = UNSET
    success: int = 0
    message: Optional[str] = UNSET
    result_code: int = 0
    result_message: Optional[str] = UNSET
    result_output: Optional[str] = UNSET


class SuccessModelDict(TypedDict):
    url: NotRequired[str]
    success: NotRequired[int]
    message: NotRequired[str]
    result_code: NotRequired[int]
    result_message: NotRequired[str]
    result_output: NotRequired[str]

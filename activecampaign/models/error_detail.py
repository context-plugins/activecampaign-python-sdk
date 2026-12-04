from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorDetail(SdkBaseModel):
    status: Optional[str] = UNSET
    title: Optional[str] = UNSET
    detail: Optional[str] = UNSET
    code: Optional[str] = UNSET


class ErrorDetailDict(TypedDict):
    status: NotRequired[str]
    title: NotRequired[str]
    detail: NotRequired[str]
    code: NotRequired[str]

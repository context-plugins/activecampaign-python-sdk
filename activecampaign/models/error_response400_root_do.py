from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_detail import ErrorDetail, ErrorDetailDict


class ErrorResponse400RootDo(SdkBaseModel):
    errors: Optional[list[ErrorDetail]] = UNSET


class ErrorResponse400RootDoDict(TypedDict):
    errors: NotRequired[list[ErrorDetailDict]]

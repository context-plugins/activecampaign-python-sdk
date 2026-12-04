from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_source import ErrorSourceOrStr


class FailureDetail(SdkBaseModel):
    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    error_source: Optional[ErrorSourceOrStr] = Field(default=UNSET, alias="errorSource")
    count: Optional[int] = UNSET


class FailureDetailDict(TypedDict):
    error_code: NotRequired[str]
    error_source: NotRequired[ErrorSourceOrStr]
    count: NotRequired[int]

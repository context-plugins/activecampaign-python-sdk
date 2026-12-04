from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OtherError(SdkBaseModel):
    success: int = 0
    message: Optional[str] = UNSET
    failure_reasons: Optional[list[str]] = Field(default=UNSET, alias="failureReasons")


class OtherErrorDict(TypedDict):
    success: NotRequired[int]
    message: NotRequired[str]
    failure_reasons: NotRequired[list[str]]

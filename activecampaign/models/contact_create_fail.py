from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failure_reason import FailureReason, FailureReasonDict


class ContactCreateFail(SdkBaseModel):
    success: int = 0
    message: Optional[str] = UNSET
    failure_reasons: Optional[list[FailureReason]] = Field(default=UNSET, alias="failureReasons")


class ContactCreateFailDict(TypedDict):
    success: NotRequired[int]
    message: NotRequired[str]
    failure_reasons: NotRequired[list[FailureReasonDict]]

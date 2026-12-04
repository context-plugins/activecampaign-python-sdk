from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailureReason(SdkBaseModel):
    contact: int = 0
    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")


class FailureReasonDict(TypedDict):
    contact: NotRequired[int]
    failure_reason: NotRequired[str]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorWithDetailWithoutStatus(SdkBaseModel):
    detail: Optional[str] = UNSET


class ErrorWithDetailWithoutStatusDict(TypedDict):
    detail: NotRequired[str]

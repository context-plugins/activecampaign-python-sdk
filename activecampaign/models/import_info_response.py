from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportInfoResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    success: Optional[list[str]] = UNSET
    failure: Optional[list[str]] = UNSET


class ImportInfoResponseDict(TypedDict):
    status: NotRequired[str]
    success: NotRequired[list[str]]
    failure: NotRequired[list[str]]

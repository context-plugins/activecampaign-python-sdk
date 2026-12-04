from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealsBulkUpdateResponse(SdkBaseModel):
    success: Optional[list[str]] = UNSET
    nochange: Optional[list[str]] = UNSET
    failed: Optional[list[Any]] = UNSET


class DealsBulkUpdateResponseDict(TypedDict):
    success: NotRequired[list[str]]
    nochange: NotRequired[list[str]]
    failed: NotRequired[list[Any]]

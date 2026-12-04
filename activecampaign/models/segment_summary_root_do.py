from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_detail_do import ErrorDetailDo, ErrorDetailDoDict


class SegmentSummaryRootDo(SdkBaseModel):
    errors: Optional[list[ErrorDetailDo]] = UNSET


class SegmentSummaryRootDoDict(TypedDict):
    errors: NotRequired[list[ErrorDetailDoDict]]

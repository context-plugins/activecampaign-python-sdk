from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source import Source, SourceDict


class ErrorDealStagesDeals422Error(SdkBaseModel):
    detail: Optional[str] = UNSET
    source: Optional[Source] = UNSET
    status: int = 0
    title: Optional[str] = UNSET


class ErrorDealStagesDeals422ErrorDict(TypedDict):
    detail: NotRequired[str]
    source: NotRequired[SourceDict]
    status: NotRequired[int]
    title: NotRequired[str]

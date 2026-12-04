from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .by_time import ByTime, ByTimeDict
from .query import Query, QueryDict


class QueryLog(SdkBaseModel):
    queries: Optional[list[Query]] = UNSET
    by_time: Optional[list[ByTime]] = UNSET
    total: float = 0.0
    mode: Optional[str] = UNSET


class QueryLogDict(TypedDict):
    queries: NotRequired[list[QueryDict]]
    by_time: NotRequired[list[ByTimeDict]]
    total: NotRequired[float]
    mode: NotRequired[str]

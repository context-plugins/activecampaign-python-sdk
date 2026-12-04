from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Query(SdkBaseModel):
    stmt: Optional[str] = UNSET
    time: float = 0.0


class QueryDict(TypedDict):
    stmt: NotRequired[str]
    time: NotRequired[float]

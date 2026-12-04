from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BroadcastMetrics(SdkBaseModel):
    id: Optional[int] = UNSET
    sends: Optional[int] = UNSET
    deliveries: Optional[int] = UNSET
    replies: Optional[int] = UNSET
    failures: Optional[int] = UNSET
    opt_outs: Optional[int] = Field(default=UNSET, alias="optOuts")
    clicks: Optional[int] = UNSET


class BroadcastMetricsDict(TypedDict):
    id: NotRequired[int]
    sends: NotRequired[int]
    deliveries: NotRequired[int]
    replies: NotRequired[int]
    failures: NotRequired[int]
    opt_outs: NotRequired[int]
    clicks: NotRequired[int]

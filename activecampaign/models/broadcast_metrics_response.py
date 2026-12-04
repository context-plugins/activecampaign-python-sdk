from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .broadcast_metrics import BroadcastMetrics, BroadcastMetricsDict


class BroadcastMetricsResponse(SdkBaseModel):
    metrics: Optional[list[BroadcastMetrics]] = UNSET


class BroadcastMetricsResponseDict(TypedDict):
    metrics: NotRequired[list[BroadcastMetricsDict]]

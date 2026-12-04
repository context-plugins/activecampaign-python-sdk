from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SmsBroadcastsMetricsSnapshotRequest(SdkBaseModel):
    ids: Optional[list[int]] = UNSET


class SmsBroadcastsMetricsSnapshotRequestDict(TypedDict):
    ids: NotRequired[list[int]]

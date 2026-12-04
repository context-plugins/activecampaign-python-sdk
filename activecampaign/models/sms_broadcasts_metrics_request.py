from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SmsBroadcastsMetricsRequest(SdkBaseModel):
    ids: Optional[list[int]] = UNSET


class SmsBroadcastsMetricsRequestDict(TypedDict):
    ids: NotRequired[list[int]]

from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class SmsBroadcastsRecipientsExportRequest(SdkBaseModel):
    start_date: Optional[Date] = UNSET
    end_date: Optional[Date] = UNSET
    engagement: Optional[list[str]] = UNSET
    deliverability: Optional[list[str]] = UNSET
    search: Optional[str] = UNSET
    order: Optional[dict[str, Any]] = UNSET


class SmsBroadcastsRecipientsExportRequestDict(TypedDict):
    start_date: NotRequired[Date]
    end_date: NotRequired[Date]
    engagement: NotRequired[list[str]]
    deliverability: NotRequired[list[str]]
    search: NotRequired[str]
    order: NotRequired[dict[str, Any]]

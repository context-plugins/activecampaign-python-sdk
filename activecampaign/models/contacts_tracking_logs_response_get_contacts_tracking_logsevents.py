from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tracking_log import TrackingLog, TrackingLogDict


class ContactsTrackingLogsResponseGetContactsTrackingLogsevents(SdkBaseModel):
    tracking_logs: Optional[list[TrackingLog]] = Field(default=UNSET, alias="trackingLogs")


class ContactsTrackingLogsResponseGetContactsTrackingLogseventsDict(TypedDict):
    tracking_logs: NotRequired[list[TrackingLogDict]]

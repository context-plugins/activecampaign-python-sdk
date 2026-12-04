from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsTrackingLogsResponse(SdkBaseModel):
    tracking_logs: Optional[list[Any]] = Field(default=UNSET, alias="trackingLogs")


class ContactsTrackingLogsResponseDict(TypedDict):
    tracking_logs: NotRequired[list[Any]]

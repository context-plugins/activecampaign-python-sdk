from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bounce_log import BounceLog, BounceLogDict


class ContactsBounceLogsResponse(SdkBaseModel):
    bounce_logs: Optional[list[BounceLog]] = Field(default=UNSET, alias="bounceLogs")


class ContactsBounceLogsResponseDict(TypedDict):
    bounce_logs: NotRequired[list[BounceLogDict]]

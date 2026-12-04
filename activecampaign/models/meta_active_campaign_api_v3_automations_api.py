from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .start import Start, StartDict


class MetaActiveCampaignApiV3AutomationsApi(SdkBaseModel):
    total: Optional[str] = UNSET
    starts: Optional[list[Start]] = UNSET
    filtered: bool = True
    sms_logs: Optional[list[Any]] = Field(default=UNSET, alias="smsLogs")


class MetaActiveCampaignApiV3AutomationsApiDict(TypedDict):
    total: NotRequired[str]
    starts: NotRequired[list[StartDict]]
    filtered: NotRequired[bool]
    sms_logs: NotRequired[list[Any]]

from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import Date, SdkBaseModel


class RangeInfo(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    start_date: Date
    end_date: Date
    timezone: str


class RangeInfoDict(TypedDict):
    start_date: Date
    end_date: Date
    timezone: str

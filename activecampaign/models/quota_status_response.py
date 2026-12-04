from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class QuotaStatusResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    quota_limit_bytes: int
    current_usage_bytes: int
    available_bytes: int


class QuotaStatusResponseDict(TypedDict):
    quota_limit_bytes: int
    current_usage_bytes: int
    available_bytes: int

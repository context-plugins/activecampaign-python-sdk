from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DealsBucket(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    count: int
    revenue_cents: int


class DealsBucketDict(TypedDict):
    count: int
    revenue_cents: int

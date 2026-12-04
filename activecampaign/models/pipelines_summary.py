from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .deals_bucket import DealsBucket, DealsBucketDict


class PipelinesSummary(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    average_deal_revenue_cents: int
    deals_open: DealsBucket
    deals_won: DealsBucket
    deals_lost: DealsBucket
    conversion_rate_percent: float


class PipelinesSummaryDict(TypedDict):
    average_deal_revenue_cents: int
    deals_open: DealsBucketDict
    deals_won: DealsBucketDict
    deals_lost: DealsBucketDict
    conversion_rate_percent: float

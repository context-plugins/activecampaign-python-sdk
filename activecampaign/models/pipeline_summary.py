from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .top_account import TopAccount, TopAccountDict


class PipelineSummary(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    name: str
    deals_open: int
    deals_won: int
    deals_lost: int
    conversion_rate_percent: float
    total_revenue_cents: int
    top_account: OptionalNullable[TopAccount] = UNSET


class PipelineSummaryDict(TypedDict):
    id: int
    name: str
    deals_open: int
    deals_won: int
    deals_lost: int
    conversion_rate_percent: float
    total_revenue_cents: int
    top_account: NotRequired[TopAccountDict | None]

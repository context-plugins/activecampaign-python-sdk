from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pipelines_summary import PipelinesSummary, PipelinesSummaryDict
from .range_info import RangeInfo, RangeInfoDict


class PipelinesSummaryResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    range_: RangeInfo = Field(alias="range")
    currency: str
    summary: PipelinesSummary


class PipelinesSummaryResponseDict(TypedDict):
    range_: RangeInfoDict
    currency: str
    summary: PipelinesSummaryDict

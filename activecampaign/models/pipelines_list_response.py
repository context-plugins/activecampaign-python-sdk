from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pagination import Pagination, PaginationDict
from .pipeline_summary import PipelineSummary, PipelineSummaryDict
from .range_info import RangeInfo, RangeInfoDict


class PipelinesListResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    range_: RangeInfo = Field(alias="range")
    currency: str
    pipelines: list[PipelineSummary]
    pagination: Pagination


class PipelinesListResponseDict(TypedDict):
    range_: RangeInfoDict
    currency: str
    pipelines: list[PipelineSummaryDict]
    pagination: PaginationDict

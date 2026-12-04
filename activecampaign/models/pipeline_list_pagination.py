from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PipelineListPagination(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    total: int
    page: int
    limit: int
    total_pages: int


class PipelineListPaginationDict(TypedDict):
    total: int
    page: int
    limit: int
    total_pages: int

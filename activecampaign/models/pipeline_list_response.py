from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pipeline_list_pagination import PipelineListPagination, PipelineListPaginationDict
from .unions.pipelines import Pipelines, PipelinesDict


class PipelineListResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    pipelines: Pipelines
    pagination: PipelineListPagination


class PipelineListResponseDict(TypedDict):
    pipelines: PipelinesDict
    pagination: PipelineListPaginationDict

from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..pipeline_response import PipelineResponse, PipelineResponseDict

Pipelines: TypeAlias = Annotated[
    list[PipelineResponse] | dict[str, PipelineResponse] | Unknown, Field(union_mode="left_to_right")
]

PipelinesDict: TypeAlias = list[PipelineResponseDict] | dict[str, PipelineResponseDict]

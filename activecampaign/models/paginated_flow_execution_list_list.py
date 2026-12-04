from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .flow_execution_list import FlowExecutionList, FlowExecutionListDict


class PaginatedFlowExecutionListList(SdkBaseModel):
    count: int
    next: OptionalNullable[str] = UNSET
    previous: OptionalNullable[str] = UNSET
    results: list[FlowExecutionList]


class PaginatedFlowExecutionListListDict(TypedDict):
    count: int
    next: NotRequired[str | None]
    previous: NotRequired[str | None]
    results: list[FlowExecutionListDict]

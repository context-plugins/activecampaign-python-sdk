from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .flow_execution_contact_list_simple import FlowExecutionContactListSimple, FlowExecutionContactListSimpleDict


class PaginatedFlowExecutionContactListSimpleList(SdkBaseModel):
    count: int
    next: OptionalNullable[str] = UNSET
    previous: OptionalNullable[str] = UNSET
    results: list[FlowExecutionContactListSimple]


class PaginatedFlowExecutionContactListSimpleListDict(TypedDict):
    count: int
    next: NotRequired[str | None]
    previous: NotRequired[str | None]
    results: list[FlowExecutionContactListSimpleDict]

from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.flow_execution_edit_source_enum import FlowExecutionEditSourceEnumOrStr
from .enums.flow_execution_execute_for_enum import FlowExecutionExecuteForEnumOrStr
from .flow_execution_contact_filter_edit import FlowExecutionContactFilterEdit, FlowExecutionContactFilterEditDict
from .patched_contact_edit import PatchedContactEdit, PatchedContactEditDict


class FlowExecutionEdit(SdkBaseModel):
    status: str
    """The status of the Flow Execution."""

    execute_for: FlowExecutionExecuteForEnumOrStr
    """* ``FILTERS`` - Filters
    * ``LIST`` - List
    * ``ALL`` - All"""

    id: Optional[UUID] = UNSET
    has_priority: Optional[bool] = UNSET
    flow_execution_variables: Optional[Any] = UNSET
    start_on: OptionalNullable[RFC3339DateTime] = UNSET
    num_contacts: Optional[int] = UNSET
    expired: Optional[int] = UNSET
    running: Optional[int] = UNSET
    completed: Optional[int] = UNSET
    canceled: Optional[int] = UNSET
    failed: Optional[int] = UNSET
    created_on: Optional[RFC3339DateTime] = UNSET
    avg_completion_time: Optional[str] = UNSET
    status_reason: str | None
    status_triggered_by: int | None
    status_last_change_on: RFC3339DateTime | None
    contact_filters: Optional[list[FlowExecutionContactFilterEdit]] = UNSET
    """The filters to use to get the Contacts that the Flow Execution will run for."""

    contact_list: Optional[list[PatchedContactEdit]] = UNSET
    """The list of Contacts that the Flow Execution will run for."""

    source: Optional[FlowExecutionEditSourceEnumOrStr] = UNSET
    """* ``HUBSPOT`` - Hubspot
    * ``API`` - Api
    * ``FRONTEND`` - Frontend"""

    is_hidden: Optional[bool] = UNSET


class FlowExecutionEditDict(TypedDict):
    status: str
    execute_for: FlowExecutionExecuteForEnumOrStr
    id: NotRequired[UUID]
    has_priority: NotRequired[bool]
    flow_execution_variables: NotRequired[Any]
    start_on: NotRequired[RFC3339DateTime | None]
    num_contacts: NotRequired[int]
    expired: NotRequired[int]
    running: NotRequired[int]
    completed: NotRequired[int]
    canceled: NotRequired[int]
    failed: NotRequired[int]
    created_on: NotRequired[RFC3339DateTime]
    avg_completion_time: NotRequired[str]
    status_reason: str | None
    status_triggered_by: int | None
    status_last_change_on: RFC3339DateTime | None
    contact_filters: NotRequired[list[FlowExecutionContactFilterEditDict]]
    contact_list: NotRequired[list[PatchedContactEditDict]]
    source: NotRequired[FlowExecutionEditSourceEnumOrStr]
    is_hidden: NotRequired[bool]

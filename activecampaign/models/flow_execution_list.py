from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.flow_execution_execute_for_enum import FlowExecutionExecuteForEnumOrStr
from .enums.flow_execution_status_enum import FlowExecutionStatusEnumOrStr
from .simple_user import SimpleUser, SimpleUserDict


class FlowExecutionList(SdkBaseModel):
    status: Optional[FlowExecutionStatusEnumOrStr] = UNSET
    """* ``PROCESSING`` - Processing
    * ``READY`` - Ready
    * ``AWAITING_CONFIRMATION`` - Awaiting Confirmation
    * ``CONFIRMED`` - Confirmed
    * ``STARTING`` - Starting
    * ``RUNNING`` - Running
    * ``COMPLETED`` - Completed
    * ``CANCELED`` - Canceled"""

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
    status_reason: OptionalNullable[str] = UNSET
    status_triggered_by: OptionalNullable[int] = UNSET
    status_last_change_on: OptionalNullable[RFC3339DateTime] = UNSET
    created_by: SimpleUser
    """The User that created the Flow Execution."""

    flow_version: UUID


class FlowExecutionListDict(TypedDict):
    status: NotRequired[FlowExecutionStatusEnumOrStr]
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
    status_reason: NotRequired[str | None]
    status_triggered_by: NotRequired[int | None]
    status_last_change_on: NotRequired[RFC3339DateTime | None]
    created_by: SimpleUserDict
    flow_version: UUID

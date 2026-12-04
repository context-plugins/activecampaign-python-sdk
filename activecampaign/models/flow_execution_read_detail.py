from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.flow_execution_execute_for_enum import FlowExecutionExecuteForEnumOrStr
from .enums.flow_execution_status_enum import FlowExecutionStatusEnumOrStr
from .flow_execution_contact_filter_edit import FlowExecutionContactFilterEdit, FlowExecutionContactFilterEditDict
from .flow_simple_read import FlowSimpleRead, FlowSimpleReadDict
from .flow_version_simple_read import FlowVersionSimpleRead, FlowVersionSimpleReadDict
from .simple_user import SimpleUser, SimpleUserDict


class FlowExecutionReadDetail(SdkBaseModel):
    status: FlowExecutionStatusEnumOrStr
    """The status of the Flow Execution.

    * ``PROCESSING`` - Processing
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
    status_reason: str | None
    status_triggered_by: SimpleUser
    status_last_change_on: RFC3339DateTime | None
    created_by: SimpleUser
    """The User that created the Flow Execution."""

    contact_filters: Optional[list[FlowExecutionContactFilterEdit]] = UNSET
    """The filters to use to get the Contacts that the Flow Execution will run for. This field isn't required if
    executing the flow for a Contact List"""

    contact_import: OptionalNullable[UUID] = UNSET
    flow: FlowSimpleRead
    """The Flow that the Flow Execution is running."""

    flow_version: FlowVersionSimpleRead
    """The Flow Version that the Flow Execution is running."""

    last_run_on: RFC3339DateTime
    """The last time that the Flow Execution was run."""


class FlowExecutionReadDetailDict(TypedDict):
    status: FlowExecutionStatusEnumOrStr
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
    status_triggered_by: SimpleUserDict
    status_last_change_on: RFC3339DateTime | None
    created_by: SimpleUserDict
    contact_filters: NotRequired[list[FlowExecutionContactFilterEditDict]]
    contact_import: NotRequired[UUID | None]
    flow: FlowSimpleReadDict
    flow_version: FlowVersionSimpleReadDict
    last_run_on: RFC3339DateTime

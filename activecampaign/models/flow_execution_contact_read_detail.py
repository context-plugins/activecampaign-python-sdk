from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .contact_read_simple import ContactReadSimple, ContactReadSimpleDict
from .enums.flow_execution_contact_status_enum import FlowExecutionContactStatusEnumOrStr
from .flow_execution_step_read_detail import FlowExecutionStepReadDetail, FlowExecutionStepReadDetailDict
from .flow_list_read import FlowListRead, FlowListReadDict
from .flow_version_simple_list_read import FlowVersionSimpleListRead, FlowVersionSimpleListReadDict
from .simple_user import SimpleUser, SimpleUserDict


class FlowExecutionContactReadDetail(SdkBaseModel):
    id: Optional[UUID] = UNSET
    contact: ContactReadSimple
    """The Contact that the Flow Execution Contact is for."""

    status: Optional[FlowExecutionContactStatusEnumOrStr] = UNSET
    """* ``READY`` - Ready
    * ``RUNNING`` - Running
    * ``COMPLETED`` - Completed
    * ``CANCELED`` - Canceled
    * ``EXPIRED`` - Expired
    * ``FAILED`` - Failed"""

    execution_steps: list[FlowExecutionStepReadDetail]
    """The Flow Execution Steps that the Flow Execution Contact has."""

    created_on: Optional[RFC3339DateTime] = UNSET
    flow_execution: OptionalNullable[UUID] = UNSET
    status_reason: str | None
    flow: FlowListRead
    """Details for the Flow"""

    flow_version: FlowVersionSimpleListRead
    """Details for the Flow Version"""

    status_triggered_by: SimpleUser
    status_last_change_on: RFC3339DateTime | None
    inbox_contact_id: UUID
    is_test: Optional[bool] = UNSET


class FlowExecutionContactReadDetailDict(TypedDict):
    id: NotRequired[UUID]
    contact: ContactReadSimpleDict
    status: NotRequired[FlowExecutionContactStatusEnumOrStr]
    execution_steps: list[FlowExecutionStepReadDetailDict]
    created_on: NotRequired[RFC3339DateTime]
    flow_execution: NotRequired[UUID | None]
    status_reason: str | None
    flow: FlowListReadDict
    flow_version: FlowVersionSimpleListReadDict
    status_triggered_by: SimpleUserDict
    status_last_change_on: RFC3339DateTime | None
    inbox_contact_id: UUID
    is_test: NotRequired[bool]

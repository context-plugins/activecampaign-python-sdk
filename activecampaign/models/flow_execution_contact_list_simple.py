from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .contact_read_simple import ContactReadSimple, ContactReadSimpleDict
from .enums.flow_execution_contact_status_enum import FlowExecutionContactStatusEnumOrStr


class FlowExecutionContactListSimple(SdkBaseModel):
    id: UUID
    contact: ContactReadSimple
    """The Contact that the Flow Execution Contact is for."""

    status: Optional[FlowExecutionContactStatusEnumOrStr] = UNSET
    """* ``READY`` - Ready
    * ``RUNNING`` - Running
    * ``COMPLETED`` - Completed
    * ``CANCELED`` - Canceled
    * ``EXPIRED`` - Expired
    * ``FAILED`` - Failed"""

    created_on: Optional[RFC3339DateTime] = UNSET
    status_reason: str | None
    is_test: Optional[bool] = UNSET
    flow_version: OptionalNullable[UUID] = UNSET
    flow: OptionalNullable[UUID] = UNSET
    flow_name: str
    """The name of the Flow that the Flow Execution Contact is for."""


class FlowExecutionContactListSimpleDict(TypedDict):
    id: UUID
    contact: ContactReadSimpleDict
    status: NotRequired[FlowExecutionContactStatusEnumOrStr]
    created_on: NotRequired[RFC3339DateTime]
    status_reason: str | None
    is_test: NotRequired[bool]
    flow_version: NotRequired[UUID | None]
    flow: NotRequired[UUID | None]
    flow_name: str

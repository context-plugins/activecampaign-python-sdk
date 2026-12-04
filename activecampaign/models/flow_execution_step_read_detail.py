from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.flow_execution_step_read_detail_status_enum import FlowExecutionStepReadDetailStatusEnumOrStr
from .flow_execution_step_whats_app_message import (
    FlowExecutionStepWhatsAppMessage,
    FlowExecutionStepWhatsAppMessageDict,
)
from .flow_step_edit import FlowStepEdit, FlowStepEditDict


class FlowExecutionStepReadDetail(SdkBaseModel):
    id: Optional[UUID] = UNSET
    step: FlowStepEdit
    status_reason: OptionalNullable[str] = UNSET
    has_error: Optional[bool] = UNSET
    expire_on: OptionalNullable[RFC3339DateTime] = UNSET
    status: Optional[FlowExecutionStepReadDetailStatusEnumOrStr] = UNSET
    """* ``WAITING_TO_START`` - Waiting To Start
    * ``NOT_EXECUTED`` - Not Executed
    * ``RUNNING`` - Running
    * ``COMPLETED`` - Completed
    * ``CANCELED`` - Canceled
    * ``FAILED`` - Failed
    * ``EXPIRED`` - Expired"""

    validation_failed_attempts: Optional[int] = UNSET
    execution_result: Optional[Any] = UNSET
    request_data: Optional[Any] = UNSET
    messages: list[FlowExecutionStepWhatsAppMessage]
    created_on: Optional[RFC3339DateTime] = UNSET
    status_triggered_by: OptionalNullable[int] = UNSET
    status_last_change_on: OptionalNullable[RFC3339DateTime] = UNSET


class FlowExecutionStepReadDetailDict(TypedDict):
    id: NotRequired[UUID]
    step: FlowStepEditDict
    status_reason: NotRequired[str | None]
    has_error: NotRequired[bool]
    expire_on: NotRequired[RFC3339DateTime | None]
    status: NotRequired[FlowExecutionStepReadDetailStatusEnumOrStr]
    validation_failed_attempts: NotRequired[int]
    execution_result: NotRequired[Any]
    request_data: NotRequired[Any]
    messages: list[FlowExecutionStepWhatsAppMessageDict]
    created_on: NotRequired[RFC3339DateTime]
    status_triggered_by: NotRequired[int | None]
    status_last_change_on: NotRequired[RFC3339DateTime | None]

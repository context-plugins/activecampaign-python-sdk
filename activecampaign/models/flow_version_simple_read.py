from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .flow_simple_read import FlowSimpleRead, FlowSimpleReadDict
from .simple_user import SimpleUser, SimpleUserDict


class FlowVersionSimpleRead(SdkBaseModel):
    id: Optional[UUID] = UNSET
    flow: FlowSimpleRead
    is_current_version: bool
    version_name: Optional[str] = UNSET
    version_description: OptionalNullable[str] = UNSET
    published_by: SimpleUser
    created_on: Optional[RFC3339DateTime] = UNSET
    last_updated_on: RFC3339DateTime
    num_contacts: Optional[int] = UNSET
    completed: Optional[int] = UNSET
    expired: Optional[int] = UNSET
    running: Optional[int] = UNSET
    canceled: Optional[int] = UNSET
    failed: Optional[int] = UNSET
    avg_completion_time: Optional[str] = UNSET


class FlowVersionSimpleReadDict(TypedDict):
    id: NotRequired[UUID]
    flow: FlowSimpleReadDict
    is_current_version: bool
    version_name: NotRequired[str]
    version_description: NotRequired[str | None]
    published_by: SimpleUserDict
    created_on: NotRequired[RFC3339DateTime]
    last_updated_on: RFC3339DateTime
    num_contacts: NotRequired[int]
    completed: NotRequired[int]
    expired: NotRequired[int]
    running: NotRequired[int]
    canceled: NotRequired[int]
    failed: NotRequired[int]
    avg_completion_time: NotRequired[str]

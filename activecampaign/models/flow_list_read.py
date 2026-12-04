from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.flow_status_enum import FlowStatusEnumOrStr
from .enums.trigger_type_enum import TriggerTypeEnumOrStr
from .simple_channel import SimpleChannel, SimpleChannelDict
from .simple_user import SimpleUser, SimpleUserDict


class FlowListRead(SdkBaseModel):
    id: UUID
    name: str
    created_by: SimpleUser
    created_on: Optional[RFC3339DateTime] = UNSET
    is_active: Optional[bool] = UNSET
    status: Optional[FlowStatusEnumOrStr] = UNSET
    """* ``DRAFT`` - Draft
    * ``PUBLISHED`` - Published"""

    is_legacy: Optional[bool] = UNSET
    channel: SimpleChannel
    num_contacts: Optional[int] = UNSET
    expired: Optional[int] = UNSET
    running: Optional[int] = UNSET
    completed: Optional[int] = UNSET
    canceled: Optional[int] = UNSET
    failed: Optional[int] = UNSET
    needs_update: Optional[bool] = UNSET
    avg_completion_time: Optional[str] = UNSET
    current_version: OptionalNullable[UUID] = UNSET
    is_template: Optional[bool] = UNSET
    trigger_type: TriggerTypeEnumOrStr
    """* ``INBOUND_ANY_MESSAGE`` - Inbound Any Message
    * ``INBOUND_SPECIFIC_MESSAGE`` - Inbound Specific Message
    * ``OUTBOUND_CAMPAIGN_API`` - Outbound Campaign Api
    * ``OUTBOUND_CAMPAIGN_CSV`` - Outbound Campaign Csv
    * ``OUTBOUND_CAMPAIGN_SEGMENT`` - Outbound Campaign Segment
    * ``OUTBOUND_ANY`` - Outbound Any
    * ``META_C2WA`` - Meta C2Wa
    * ``INTEGRATIONS_HUBSPOT`` - Integrations Hubspot
    * ``INTEGRATIONS_ZAPIER`` - Integrations Zapier
    * ``FROM_FLOW`` - From Flow
    * ``CSAT`` - Csat
    * ``OTHER`` - Other"""

    trigger_config: Optional[Any] = UNSET
    test_version: OptionalNullable[UUID] = UNSET
    upgrade_version: OptionalNullable[UUID] = UNSET
    legacy_version: OptionalNullable[UUID] = UNSET


class FlowListReadDict(TypedDict):
    id: UUID
    name: str
    created_by: SimpleUserDict
    created_on: NotRequired[RFC3339DateTime]
    is_active: NotRequired[bool]
    status: NotRequired[FlowStatusEnumOrStr]
    is_legacy: NotRequired[bool]
    channel: SimpleChannelDict
    num_contacts: NotRequired[int]
    expired: NotRequired[int]
    running: NotRequired[int]
    completed: NotRequired[int]
    canceled: NotRequired[int]
    failed: NotRequired[int]
    needs_update: NotRequired[bool]
    avg_completion_time: NotRequired[str]
    current_version: NotRequired[UUID | None]
    is_template: NotRequired[bool]
    trigger_type: TriggerTypeEnumOrStr
    trigger_config: NotRequired[Any]
    test_version: NotRequired[UUID | None]
    upgrade_version: NotRequired[UUID | None]
    legacy_version: NotRequired[UUID | None]

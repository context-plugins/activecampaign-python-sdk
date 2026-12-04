from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.flow_status_enum import FlowStatusEnumOrStr
from .enums.trigger_type_enum import TriggerTypeEnumOrStr
from .simple_channel import SimpleChannel, SimpleChannelDict
from .simple_user import SimpleUser, SimpleUserDict


class FlowSimpleRead(SdkBaseModel):
    id: str
    name: str
    created_by: SimpleUser
    created_on: Optional[RFC3339DateTime] = UNSET
    is_active: Optional[bool] = UNSET
    status: Optional[FlowStatusEnumOrStr] = UNSET
    """* ``DRAFT`` - Draft
    * ``PUBLISHED`` - Published"""

    is_legacy: Optional[bool] = UNSET
    channel: SimpleChannel
    flow_execution_variables: OptionalNullable[list[str]] = UNSET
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


class FlowSimpleReadDict(TypedDict):
    id: str
    name: str
    created_by: SimpleUserDict
    created_on: NotRequired[RFC3339DateTime]
    is_active: NotRequired[bool]
    status: NotRequired[FlowStatusEnumOrStr]
    is_legacy: NotRequired[bool]
    channel: SimpleChannelDict
    flow_execution_variables: NotRequired[list[str] | None]
    trigger_type: TriggerTypeEnumOrStr
    trigger_config: NotRequired[Any]

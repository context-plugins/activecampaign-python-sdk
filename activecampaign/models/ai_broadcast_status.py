from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.source_active_campaign_sms_broadcast_ai_api import SourceActiveCampaignSmsBroadcastAiApiOrStr
from .enums.status import StatusOrStr


class AiBroadcastStatus(SdkBaseModel):
    source: Optional[SourceActiveCampaignSmsBroadcastAiApiOrStr] = UNSET
    status: Optional[StatusOrStr] = UNSET
    broadcast_id: OptionalNullable[int] = Field(default=UNSET, alias="broadcastId")


class AiBroadcastStatusDict(TypedDict):
    source: NotRequired[SourceActiveCampaignSmsBroadcastAiApiOrStr]
    status: NotRequired[StatusOrStr]
    broadcast_id: NotRequired[int | None]

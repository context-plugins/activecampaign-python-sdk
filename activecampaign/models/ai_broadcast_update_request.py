from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.source_active_campaign_sms_broadcast_ai_api import SourceActiveCampaignSmsBroadcastAiApiOrStr


class AiBroadcastUpdateRequest(SdkBaseModel):
    source: SourceActiveCampaignSmsBroadcastAiApiOrStr
    prompt: str
    tone: str
    broadcast_id: int = Field(alias="broadcastId")


class AiBroadcastUpdateRequestDict(TypedDict):
    source: SourceActiveCampaignSmsBroadcastAiApiOrStr
    prompt: str
    tone: str
    broadcast_id: int

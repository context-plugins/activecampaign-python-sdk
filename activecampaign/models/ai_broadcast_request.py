from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.source_active_campaign_sms_broadcast_ai_api import SourceActiveCampaignSmsBroadcastAiApiOrStr


class AiBroadcastRequest(SdkBaseModel):
    source: SourceActiveCampaignSmsBroadcastAiApiOrStr
    prompt: str
    """User prompt for AI generation"""

    tone: str
    """Desired tone for the message"""


class AiBroadcastRequestDict(TypedDict):
    source: SourceActiveCampaignSmsBroadcastAiApiOrStr
    prompt: str
    tone: str

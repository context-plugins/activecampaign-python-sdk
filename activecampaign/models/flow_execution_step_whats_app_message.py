from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .whats_app_message import WhatsAppMessage, WhatsAppMessageDict


class FlowExecutionStepWhatsAppMessage(SdkBaseModel):
    message: WhatsAppMessage


class FlowExecutionStepWhatsAppMessageDict(TypedDict):
    message: WhatsAppMessageDict

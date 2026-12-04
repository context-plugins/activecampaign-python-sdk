from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WhatsAppTemplateSendPublicResponse(SdkBaseModel):
    id: UUID
    """Message Id"""

    conversation: UUID
    """Message Conversation Id"""


class WhatsAppTemplateSendPublicResponseDict(TypedDict):
    id: UUID
    conversation: UUID

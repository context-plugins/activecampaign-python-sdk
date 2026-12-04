from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .conversation_tag import ConversationTag, ConversationTagDict
from .enums.conversation_source_enum import ConversationSourceEnumOrStr
from .enums.conversation_status_enum import ConversationStatusEnumOrStr
from .user_simple import UserSimple, UserSimpleDict
from .whats_app_message_simple import WhatsAppMessageSimple, WhatsAppMessageSimpleDict


class ConversationReadSimple(SdkBaseModel):
    id: str
    """The UUID of the Conversation."""

    contact: UUID
    status: ConversationStatusEnumOrStr
    first_message: WhatsAppMessageSimple
    """The first Message of the Conversation."""

    assigned: list[UserSimple]
    """The Users assigned to the Conversation."""

    tags: Optional[list[ConversationTag]] = UNSET
    """The Tags assigned to the Conversation."""

    created_on: RFC3339DateTime
    source: ConversationSourceEnumOrStr
    assigned_team: Optional[int] = UNSET
    """The ID of the Team assigned to the Conversation."""

    channel: OptionalNullable[int] = UNSET


class ConversationReadSimpleDict(TypedDict):
    id: str
    contact: UUID
    status: ConversationStatusEnumOrStr
    first_message: WhatsAppMessageSimpleDict
    assigned: list[UserSimpleDict]
    tags: NotRequired[list[ConversationTagDict]]
    created_on: RFC3339DateTime
    source: ConversationSourceEnumOrStr
    assigned_team: NotRequired[int]
    channel: NotRequired[int | None]

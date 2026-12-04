from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .conversation_tag import ConversationTag, ConversationTagDict
from .enums.conversation_source_enum import ConversationSourceEnumOrStr
from .enums.conversation_status_enum import ConversationStatusEnumOrStr
from .user_basic_edit import UserBasicEdit, UserBasicEditDict


class PatchedConversationEdit(SdkBaseModel):
    id: Optional[str] = UNSET
    """The UUID of the Conversation."""

    contact: Optional[UUID] = UNSET
    status: Optional[ConversationStatusEnumOrStr] = UNSET
    """* ``CREATED`` - Created
    * ``FLOW`` - Flow
    * ``NEW`` - New
    * ``IN_PROGRESS`` - In Progress
    * ``RESOLVED`` - Resolved
    * ``CLOSED`` - Closed"""

    assigned: Optional[list[UserBasicEdit]] = UNSET
    """The Users assigned to the Conversation."""

    tags: Optional[list[ConversationTag]] = UNSET
    """The Tags assigned to the Conversation."""

    created_on: Optional[RFC3339DateTime] = UNSET
    source: Optional[ConversationSourceEnumOrStr] = UNSET
    assigned_team: Optional[int] = UNSET
    """The ID of the Team assigned to the Conversation."""

    channel: OptionalNullable[int] = UNSET


class PatchedConversationEditDict(TypedDict):
    id: NotRequired[str]
    contact: NotRequired[UUID]
    status: NotRequired[ConversationStatusEnumOrStr]
    assigned: NotRequired[list[UserBasicEditDict]]
    tags: NotRequired[list[ConversationTagDict]]
    created_on: NotRequired[RFC3339DateTime]
    source: NotRequired[ConversationSourceEnumOrStr]
    assigned_team: NotRequired[int]
    channel: NotRequired[int | None]

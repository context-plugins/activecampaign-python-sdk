from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message_messages_response import MessageMessagesResponse, MessageMessagesResponseDict


class MessagesResponse(SdkBaseModel):
    message: Optional[MessageMessagesResponse] = UNSET


class MessagesResponseDict(TypedDict):
    message: NotRequired[MessageMessagesResponseDict]

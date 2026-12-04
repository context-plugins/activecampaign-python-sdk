from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message_messages_request import MessageMessagesRequest, MessageMessagesRequestDict


class MessagesRequestUpdateAMessage(SdkBaseModel):
    message: Optional[MessageMessagesRequest] = UNSET


class MessagesRequestUpdateAMessageDict(TypedDict):
    message: NotRequired[MessageMessagesRequestDict]

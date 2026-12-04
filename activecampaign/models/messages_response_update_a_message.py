from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message_messages_response_update_a_message import (
    MessageMessagesResponseUpdateAMessage,
    MessageMessagesResponseUpdateAMessageDict,
)


class MessagesResponseUpdateAMessage(SdkBaseModel):
    message: Optional[MessageMessagesResponseUpdateAMessage] = UNSET


class MessagesResponseUpdateAMessageDict(TypedDict):
    message: NotRequired[MessageMessagesResponseUpdateAMessageDict]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message_messages_response_retrieve_a_message import (
    MessageMessagesResponseRetrieveAMessage,
    MessageMessagesResponseRetrieveAMessageDict,
)


class MessagesResponseRetrieveAMessage(SdkBaseModel):
    message: Optional[MessageMessagesResponseRetrieveAMessage] = UNSET


class MessagesResponseRetrieveAMessageDict(TypedDict):
    message: NotRequired[MessageMessagesResponseRetrieveAMessageDict]

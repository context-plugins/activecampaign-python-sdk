from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message import Message, MessageDict


class MessagesRequest(SdkBaseModel):
    message: Optional[Message] = UNSET


class MessagesRequestDict(TypedDict):
    message: NotRequired[MessageDict]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MessageMessagesRequest(SdkBaseModel):
    fromname: Optional[str] = UNSET
    """Name of sender"""

    fromemail: Optional[str] = UNSET
    """Email of sender"""

    reply2: Optional[str] = UNSET
    """Reply email for the recipient to reply to"""

    subject: Optional[str] = UNSET
    """Subject of message"""

    preheader_text: Optional[str] = UNSET
    """Preheader Text"""

    name: Optional[str] = UNSET
    """Name of the message"""

    text: Optional[str] = UNSET
    """Text content"""

    html: Optional[str] = UNSET
    """HTML Content"""


class MessageMessagesRequestDict(TypedDict):
    fromname: NotRequired[str]
    fromemail: NotRequired[str]
    reply2: NotRequired[str]
    subject: NotRequired[str]
    preheader_text: NotRequired[str]
    name: NotRequired[str]
    text: NotRequired[str]
    html: NotRequired[str]

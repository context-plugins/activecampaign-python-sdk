from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Message(SdkBaseModel):
    fromname: str
    """Name of sender"""

    email: str
    """Email of sender"""

    reply2: str
    """Reply email for the recipient to reply to"""

    subject: Optional[str] = UNSET
    """Subject of message"""

    preheader_text: Optional[str] = UNSET
    """Preheader Text"""


class MessageDict(TypedDict):
    fromname: str
    email: str
    reply2: str
    subject: NotRequired[str]
    preheader_text: NotRequired[str]

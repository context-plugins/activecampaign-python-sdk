from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusBroadcastMessage(str, Enum):
    """Current status of the broadcast"""

    DRAFT = "draft"
    SCHEDULED = "scheduled"
    SENT = "sent"
    PENDING_REVIEW = "pending_review"
    SENDING = "sending"

    __str__ = str.__str__


StatusBroadcastMessageOrStr: TypeAlias = Annotated[
    StatusBroadcastMessage | str, open_enum_validator(StatusBroadcastMessage)
]

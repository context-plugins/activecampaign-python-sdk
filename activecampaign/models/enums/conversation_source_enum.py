from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConversationSourceEnum(str, Enum):
    """* ``INBOX`` - Inbox
    * ``AUTO_RESPONSE`` - Auto Response
    * ``API`` - Api
    * ``BROADCAST`` - Broadcast
    * ``FLOW`` - Flow
    * ``UNKNOWN`` - Unknown"""

    INBOX = "INBOX"
    AUTO_RESPONSE = "AUTO_RESPONSE"
    API = "API"
    BROADCAST = "BROADCAST"
    FLOW = "FLOW"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


ConversationSourceEnumOrStr: TypeAlias = Annotated[
    ConversationSourceEnum | str, open_enum_validator(ConversationSourceEnum)
]

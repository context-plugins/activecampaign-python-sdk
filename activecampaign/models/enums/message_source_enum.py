from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageSourceEnum(str, Enum):
    """* ``INBOUND`` - Inbound
    * ``INBOX`` - Inbox
    * ``AUTO_RESPONSE`` - Auto Response
    * ``API`` - Api
    * ``BROADCAST`` - Broadcast
    * ``FLOW`` - Flow"""

    INBOUND = "INBOUND"
    INBOX = "INBOX"
    AUTO_RESPONSE = "AUTO_RESPONSE"
    API = "API"
    BROADCAST = "BROADCAST"
    FLOW = "FLOW"

    __str__ = str.__str__


MessageSourceEnumOrStr: TypeAlias = Annotated[MessageSourceEnum | str, open_enum_validator(MessageSourceEnum)]

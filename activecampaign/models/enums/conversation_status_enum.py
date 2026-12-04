from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConversationStatusEnum(str, Enum):
    """* ``CREATED`` - Created
    * ``FLOW`` - Flow
    * ``NEW`` - New
    * ``IN_PROGRESS`` - In Progress
    * ``RESOLVED`` - Resolved
    * ``CLOSED`` - Closed"""

    CREATED = "CREATED"
    FLOW = "FLOW"
    NEW = "NEW"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"

    __str__ = str.__str__


ConversationStatusEnumOrStr: TypeAlias = Annotated[
    ConversationStatusEnum | str, open_enum_validator(ConversationStatusEnum)
]

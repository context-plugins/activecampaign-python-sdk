from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChannelStatusEnum(str, Enum):
    """* ``NEW`` - New
    * ``ACTIVE`` - Active
    * ``INACTIVE`` - Inactive"""

    NEW = "NEW"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


ChannelStatusEnumOrStr: TypeAlias = Annotated[ChannelStatusEnum | str, open_enum_validator(ChannelStatusEnum)]

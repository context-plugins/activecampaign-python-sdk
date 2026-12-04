from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Channel(str, Enum):
    ALL = "\"all\""
    ALL_SMS = "\"allSms\""
    ALL_EMAIL = "\"allEmail\""
    SEVERAL = "\"several\""

    __str__ = str.__str__


ChannelOrStr: TypeAlias = Annotated[Channel | str, open_enum_validator(Channel)]

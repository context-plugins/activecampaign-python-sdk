from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnswerOptionsRenderEnum(str, Enum):
    """* ``BUTTONS`` - Buttons
    * ``LIST`` - List
    * ``EMOJIS`` - Emojis
    * ``NUMBERS`` - Numbers"""

    BUTTONS = "BUTTONS"
    LIST = "LIST"
    EMOJIS = "EMOJIS"
    NUMBERS = "NUMBERS"

    __str__ = str.__str__


AnswerOptionsRenderEnumOrStr: TypeAlias = Annotated[
    AnswerOptionsRenderEnum | str, open_enum_validator(AnswerOptionsRenderEnum)
]

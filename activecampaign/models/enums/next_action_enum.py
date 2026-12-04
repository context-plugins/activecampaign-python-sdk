from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NextActionEnum(str, Enum):
    """* ``ANY_RESPONSE`` - Any Response
    * ``BUTTON_RESPONSE`` - Button Response
    * ``CONTINUE`` - Continue"""

    ANY_RESPONSE = "ANY_RESPONSE"
    BUTTON_RESPONSE = "BUTTON_RESPONSE"
    CONTINUE = "CONTINUE"

    __str__ = str.__str__


NextActionEnumOrStr: TypeAlias = Annotated[NextActionEnum | str, open_enum_validator(NextActionEnum)]

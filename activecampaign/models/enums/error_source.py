from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorSource(str, Enum):
    AC = "ac"
    TWILIO = "twilio"

    __str__ = str.__str__


ErrorSourceOrStr: TypeAlias = Annotated[ErrorSource | str, open_enum_validator(ErrorSource)]

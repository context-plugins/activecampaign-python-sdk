from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlowExecutionCreateRequestExecuteForEnum(str, Enum):
    """* ``LIST`` - LIST"""

    LIST = "LIST"

    __str__ = str.__str__


FlowExecutionCreateRequestExecuteForEnumOrStr: TypeAlias = Annotated[
    FlowExecutionCreateRequestExecuteForEnum | str, open_enum_validator(FlowExecutionCreateRequestExecuteForEnum)
]

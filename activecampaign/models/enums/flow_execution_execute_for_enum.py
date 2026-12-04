from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlowExecutionExecuteForEnum(str, Enum):
    """* ``FILTERS`` - Filters
    * ``LIST`` - List
    * ``ALL`` - All"""

    FILTERS = "FILTERS"
    LIST = "LIST"
    ALL = "ALL"

    __str__ = str.__str__


FlowExecutionExecuteForEnumOrStr: TypeAlias = Annotated[
    FlowExecutionExecuteForEnum | str, open_enum_validator(FlowExecutionExecuteForEnum)
]

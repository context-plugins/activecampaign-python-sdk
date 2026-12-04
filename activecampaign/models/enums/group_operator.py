from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupOperator(str, Enum):
    AND = "and"
    OR = "or"

    __str__ = str.__str__


GroupOperatorOrStr: TypeAlias = Annotated[GroupOperator | str, open_enum_validator(GroupOperator)]

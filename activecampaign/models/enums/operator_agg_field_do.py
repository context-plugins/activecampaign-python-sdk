from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatorAggFieldDo(str, Enum):
    U003D = "="
    U003C = "<"
    U003E = ">"
    U003CU003D = "<="
    U003EU003D = ">="
    U0021U003D = "!="
    CONTAINS = "contains"
    DOES_NOT_CONTAIN = "does not contain"
    IS = "is"
    IS_NOT = "is not"
    NOT_EMPTY = "not empty"
    EMPTY = "empty"
    WILDCARD_MATCH = "wildcard match"
    AGGREGATE_OF = "aggregate of"
    MEMBER = ""

    __str__ = str.__str__


OperatorAggFieldDoOrStr: TypeAlias = Annotated[OperatorAggFieldDo | str, open_enum_validator(OperatorAggFieldDo)]

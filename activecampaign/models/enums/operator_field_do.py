from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatorFieldDo(str, Enum):
    """All possible operators for evaluating the field's value against the ``value`` field"""

    U003D = "="
    U003C = "<"
    U003E = ">"
    U003CU003D = "<="
    U003EU003D = ">="
    U0021U003D = "!="
    STARTS_WITH = "starts with"
    DOES_NOT_START_WITH = "does not start with"
    CONTAINS = "contains"
    DOES_NOT_CONTAIN = "does not contain"
    IS = "is"
    IS_NOT = "is not"
    IS_IN_ANY = "is in any"
    MISSING_AT_LEAST_ONE = "missing at least one"
    EMPTY = "empty"
    NOT_EMPTY = "not empty"
    EMPTY2 = "empty|="
    EMPTY3 = "empty|<"
    EMPTY4 = "empty|<="
    WILDCARD_MATCH = "wildcard match"
    ANY = "any"
    NOT_PREVIOUS = "not_previous"
    BETWEEN = "between"
    NOT_BETWEEN = "not between"
    ALL = "all"
    NONE = "none"
    MEMBER = ""

    __str__ = str.__str__


OperatorFieldDoOrStr: TypeAlias = Annotated[OperatorFieldDo | str, open_enum_validator(OperatorFieldDo)]

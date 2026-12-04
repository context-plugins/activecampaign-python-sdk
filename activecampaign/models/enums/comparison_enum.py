from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonEnum(str, Enum):
    """* ``exact`` - Exact
    * ``!exact`` - Different
    * ``gte`` - Gte
    * ``gt`` - Gt
    * ``lte`` - Lte
    * ``lt`` - Lt
    * ``isnull`` - Is Null
    * ``!isnull`` - Not Null
    * ``icontains`` - Contains
    * ``!icontains`` - Not Contains"""

    EXACT = "exact"
    EXACT2 = "!exact"
    GTE = "gte"
    GT = "gt"
    LTE = "lte"
    LT = "lt"
    ISNULL = "isnull"
    ISNULL2 = "!isnull"
    ICONTAINS = "icontains"
    ICONTAINS2 = "!icontains"

    __str__ = str.__str__


ComparisonEnumOrStr: TypeAlias = Annotated[ComparisonEnum | str, open_enum_validator(ComparisonEnum)]

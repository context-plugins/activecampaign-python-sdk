from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMatchAllDataDo(str, Enum):
    MATCH_ALL = "matchAll"

    __str__ = str.__str__


TypeMatchAllDataDoOrStr: TypeAlias = Annotated[TypeMatchAllDataDo | str, open_enum_validator(TypeMatchAllDataDo)]

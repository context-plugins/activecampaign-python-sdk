from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FiltersSentiment(str, Enum):
    _1 = "1"
    _2_OR_3 = "2 or 3"

    __str__ = str.__str__


FiltersSentimentOrStr: TypeAlias = Annotated[FiltersSentiment | str, open_enum_validator(FiltersSentiment)]

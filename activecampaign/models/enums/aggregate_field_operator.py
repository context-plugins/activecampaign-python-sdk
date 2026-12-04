from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AggregateFieldOperator(str, Enum):
    """Compares the aggregate count of occurrences to the value of the ``aggregate_field_value`` field. Description of
    Values:
    * "" - Entire AggregateDO object will be ignored
    * "between" - Aggregate must be between ``aggregate_field_start_value`` and ``aggregate_field_end_value``
    * "most_recent" - Only the most recent record of the given SourceObject type will be looked at.
    * "all" - All records of the given SourceObject type will considered.
    * "" - aggregation is ignored "aggregate_most_recent_field" is required if "most_recent" is used.
    * All other values relate directly to only the aggregate_field_value field"""

    U003D = "="
    U0021U003D = "!="
    U003C = "<"
    U003E = ">"
    U003CU003D = "<="
    U003EU003D = ">="
    BETWEEN = "between"
    MOST_RECENT = "most_recent"
    ALL = "all"
    MEMBER = ""

    __str__ = str.__str__


AggregateFieldOperatorOrStr: TypeAlias = Annotated[
    AggregateFieldOperator | str, open_enum_validator(AggregateFieldOperator)
]

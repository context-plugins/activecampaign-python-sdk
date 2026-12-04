from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AggregateFieldTimeWithinUnit(str, Enum):
    """Look for aggregations within the aggregate_field_time_within_value with units equal to this value. Not required
    if ``aggregate_field_operator`` is empty. If empty when ``aggregate_field_operator`` is not empty, "days" will be
    assumed."""

    HOURS = "hours"
    DAYS = "days"
    WEEKS = "weeks"
    MONTHS = "months"
    MEMBER = ""

    __str__ = str.__str__


AggregateFieldTimeWithinUnitOrStr: TypeAlias = Annotated[
    AggregateFieldTimeWithinUnit | str, open_enum_validator(AggregateFieldTimeWithinUnit)
]

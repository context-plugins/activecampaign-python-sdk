from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agg_field_do import AggFieldDo, AggFieldDoDict
from .enums.aggregate_field_operator import AggregateFieldOperator, AggregateFieldOperatorOrStr
from .enums.aggregate_field_time_within_unit import AggregateFieldTimeWithinUnit, AggregateFieldTimeWithinUnitOrStr


class AggregateDo(SdkBaseModel):
    """(Optional) AggregateDO allows for requiring a count of discrete matches against the simple (non-aggregate part of
    a) condition before the entire condition is considered satisfied."""

    aggregate_field_operator: AggregateFieldOperatorOrStr = AggregateFieldOperator.MEMBER
    """Compares the aggregate count of occurrences to the value of the ``aggregate_field_value`` field. Description of
    Values:
    * "" - Entire AggregateDO object will be ignored
    * "between" - Aggregate must be between ``aggregate_field_start_value`` and ``aggregate_field_end_value``
    * "most_recent" - Only the most recent record of the given SourceObject type will be looked at.
    * "all" - All records of the given SourceObject type will considered.
    * "" - aggregation is ignored "aggregate_most_recent_field" is required if "most_recent" is used.
    * All other values relate directly to only the aggregate_field_value field"""

    aggregate_field_start_value: Optional[str] = UNSET
    aggregate_field_end_value: Optional[str] = UNSET
    aggregate_field_value: Optional[str] = UNSET
    aggregate_field_time_within_unit: AggregateFieldTimeWithinUnitOrStr = AggregateFieldTimeWithinUnit.DAYS
    """Look for aggregations within the aggregate_field_time_within_value with units equal to this value. Not required
    if ``aggregate_field_operator`` is empty. If empty when ``aggregate_field_operator`` is not empty, "days" will be
    assumed."""

    aggregate_field_time_within_value: Optional[int] = UNSET
    """Number of aggregate_field_time_within_unit to look for aggregations within. Not required if
    ``aggregate_field_operator`` is empty. When ``aggregate_field_operator`` is not empty, value must be greater than 0
    and less than or equal to the maximum value for the unit specified, which are as follows:
    * hours - 2160
    * days - 90
    * weeks - 13
    * months - 3"""

    aggregate_most_recent_field: Optional[AggFieldDo] = UNSET
    """Required if the aggregate objects is using the "most_recent" operator. This AggFieldDO defines the query logic
    that the most recent object must satisfy. When this field is present, the ConditionDO.fields attribute is used to
    specify the requirements prior to selecting the most recent record."""


class AggregateDoDict(TypedDict):
    aggregate_field_operator: NotRequired[AggregateFieldOperatorOrStr]
    aggregate_field_start_value: NotRequired[str]
    aggregate_field_end_value: NotRequired[str]
    aggregate_field_value: NotRequired[str]
    aggregate_field_time_within_unit: NotRequired[AggregateFieldTimeWithinUnitOrStr]
    aggregate_field_time_within_value: NotRequired[int]
    aggregate_most_recent_field: NotRequired[AggFieldDoDict]

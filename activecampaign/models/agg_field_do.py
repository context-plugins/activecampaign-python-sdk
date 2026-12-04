from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.data_type import DataTypeOrStr
from .enums.operator_agg_field_do import OperatorAggFieldDoOrStr


class AggFieldDo(SdkBaseModel):
    """Required if the aggregate objects is using the "most_recent" operator. This AggFieldDO defines the query logic
    that the most recent object must satisfy. When this field is present, the ConditionDO.fields attribute is used to
    specify the requirements prior to selecting the most recent record."""

    value: str
    """Value the ``name`` field's value should be evaluated against. Sometimes optional based on ``operator``"""

    data_type: DataTypeOrStr
    name: str
    """Field whose value will be evaluated"""

    operator: OperatorAggFieldDoOrStr


class AggFieldDoDict(TypedDict):
    value: str
    data_type: DataTypeOrStr
    name: str
    operator: OperatorAggFieldDoOrStr

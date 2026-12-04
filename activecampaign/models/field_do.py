from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_type import DataTypeOrStr
from .enums.operator_field_do import OperatorFieldDoOrStr


class FieldDo(SdkBaseModel):
    value: str
    """Value the ``name`` field's value should be evaluated against. Sometimes optional based on ``operator``"""

    data_type: DataTypeOrStr
    name: str
    """Field whose value will be evaluated"""

    operator: OperatorFieldDoOrStr
    """All possible operators for evaluating the field's value against the ``value`` field"""

    external: Optional[bool] = UNSET
    """(Optional. Default False) If ``external`` is present and True, then the value of this FieldDO's "value" attribute
    is ignored and the externalId passed at-query time is used as the value of this FieldDO's "value" attribute. This
    attribute is commonly used to ensure the same pre-determined object satisfies multiple conditions"""


class FieldDoDict(TypedDict):
    value: str
    data_type: DataTypeOrStr
    name: str
    operator: OperatorFieldDoOrStr
    external: NotRequired[bool]

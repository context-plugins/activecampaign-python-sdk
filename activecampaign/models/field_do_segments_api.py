from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.data_type import DataTypeOrStr
from .enums.operator_field_do import OperatorFieldDoOrStr


class FieldDoSegmentsApi(SdkBaseModel):
    value: str
    """Value the ``name`` field's value should be evaluated against. Sometimes optional based on ``operator``"""

    data_type: DataTypeOrStr
    name: str
    """Field whose value will be evaluated"""

    operator: OperatorFieldDoOrStr
    """All possible operators for evaluating the field's value against the ``value`` field"""

    external: bool = False
    """(Optional. Default False) If ``external`` is present and true, then the value of this FieldDO's "value" attribute
    is ignored and the externalId passed at-query time is used as the value of this FieldDO's "value" attribute.
    Segments with an ``"external": true`` value will not evaluate without and external-id defined at request time. This
    attribute is commonly used to ensure the same pre-determined object satisfies multiple conditions"""


class FieldDoSegmentsApiDict(TypedDict):
    value: str
    data_type: DataTypeOrStr
    name: str
    operator: OperatorFieldDoOrStr
    external: NotRequired[bool]

from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_do import AggregateDo, AggregateDoDict
from .field_do import FieldDo, FieldDoDict


class ConditionDo(SdkBaseModel):
    field_aggregate: Optional[AggregateDo] = UNSET
    """(Optional) AggregateDO allows for requiring a count of discrete matches against the simple (non-aggregate part of
    a) condition before the entire condition is considered satisfied."""

    fields: list[FieldDo]
    """Defines the fields, values, types, and their operators. These act as search criteria for the Segment's
    condition."""

    hash: Optional[str] = UNSET
    """Sha1 Hash of the Condition's simple logic and its aggregation logic"""

    hash_simple: Optional[str] = UNSET
    """Sha1 Hash of the Condition's simple logic"""

    id: Optional[str] = UNSET
    """Numeric unique identifier for the Condition"""

    object_type: Literal["tag"] = "tag"
    """Name of the Object being evaluated"""

    source_system: Literal["activecampaign"] = "activecampaign"
    """Namespace of Object being evaluated"""


class ConditionDoDict(TypedDict):
    field_aggregate: NotRequired[AggregateDoDict]
    fields: list[FieldDoDict]
    hash: NotRequired[str]
    hash_simple: NotRequired[str]
    id: NotRequired[str]
    object_type: Literal["tag"]
    source_system: Literal["activecampaign"]

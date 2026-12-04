from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.weekday_enum import WeekdayEnumOrInt


class FlowStepTimeWindow(SdkBaseModel):
    weekday: WeekdayEnumOrInt
    is_available: Optional[bool] = UNSET
    start_at: OptionalNullable[RFC3339DateTime] = UNSET
    end_at: OptionalNullable[RFC3339DateTime] = UNSET


class FlowStepTimeWindowDict(TypedDict):
    weekday: WeekdayEnumOrInt
    is_available: NotRequired[bool]
    start_at: NotRequired[RFC3339DateTime | None]
    end_at: NotRequired[RFC3339DateTime | None]

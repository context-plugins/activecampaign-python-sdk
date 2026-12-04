from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SmsCredits(SdkBaseModel):
    period: Optional[str] = UNSET
    next_refill_date: Optional[str] = Field(default=UNSET, alias="nextRefillDate")
    included_this_period: Optional[int] = Field(default=UNSET, alias="includedThisPeriod")
    used_this_period: Optional[int] = Field(default=UNSET, alias="usedThisPeriod")
    extra: Optional[int] = UNSET
    available: Optional[int] = UNSET


class SmsCreditsDict(TypedDict):
    period: NotRequired[str]
    next_refill_date: NotRequired[str]
    included_this_period: NotRequired[int]
    used_this_period: NotRequired[int]
    extra: NotRequired[int]
    available: NotRequired[int]

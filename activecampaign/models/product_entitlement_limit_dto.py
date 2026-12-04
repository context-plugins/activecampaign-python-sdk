from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class ProductEntitlementLimitDto(SdkBaseModel):
    included_units: int = 0
    purchased_units: int = 0
    period: OptionalNullable[str] = UNSET


class ProductEntitlementLimitDtoDict(TypedDict):
    included_units: NotRequired[int]
    purchased_units: NotRequired[int]
    period: NotRequired[str | None]

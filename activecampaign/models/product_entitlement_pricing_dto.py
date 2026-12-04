from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProductEntitlementPricingDto(SdkBaseModel):
    recurring: bool
    subtotal: int


class ProductEntitlementPricingDtoDict(TypedDict):
    recurring: bool
    subtotal: int

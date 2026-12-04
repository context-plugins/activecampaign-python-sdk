from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .product_entitlement_limit_dto import ProductEntitlementLimitDto, ProductEntitlementLimitDtoDict
from .product_entitlement_pricing_dto import ProductEntitlementPricingDto, ProductEntitlementPricingDtoDict


class ProductEntitlementDto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    code: OptionalNullable[str] = UNSET
    limit: OptionalNullable[ProductEntitlementLimitDto] = UNSET
    pricing: OptionalNullable[ProductEntitlementPricingDto] = UNSET


class ProductEntitlementDtoDict(TypedDict):
    code: NotRequired[str | None]
    limit: NotRequired[ProductEntitlementLimitDtoDict | None]
    pricing: NotRequired[ProductEntitlementPricingDtoDict | None]

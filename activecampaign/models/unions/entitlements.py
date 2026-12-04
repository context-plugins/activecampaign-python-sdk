from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..product_entitlement_dto import ProductEntitlementDto, ProductEntitlementDtoDict

Entitlements: TypeAlias = Annotated[
    list[ProductEntitlementDto] | dict[str, ProductEntitlementDto] | Unknown, Field(union_mode="left_to_right")
]

EntitlementsDict: TypeAlias = list[ProductEntitlementDtoDict] | dict[str, ProductEntitlementDtoDict]

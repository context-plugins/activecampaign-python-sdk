from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EcomOrderProduct(SdkBaseModel):
    externalid: Optional[str] = UNSET
    name: Optional[str] = UNSET
    price: int = 0
    quantity: int = 0
    category: Optional[str] = UNSET
    sku: Optional[str] = UNSET
    description: Optional[str] = UNSET
    image_url: Optional[str] = Field(default=UNSET, alias="imageUrl")
    product_url: Optional[str] = Field(default=UNSET, alias="productUrl")


class EcomOrderProductDict(TypedDict):
    externalid: NotRequired[str]
    name: NotRequired[str]
    price: NotRequired[int]
    quantity: NotRequired[int]
    category: NotRequired[str]
    sku: NotRequired[str]
    description: NotRequired[str]
    image_url: NotRequired[str]
    product_url: NotRequired[str]

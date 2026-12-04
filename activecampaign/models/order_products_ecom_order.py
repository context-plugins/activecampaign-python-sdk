from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrderProductsEcomOrder(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the product"""

    price: Optional[int] = UNSET
    """The price of the product, in cents. (i.e. $456.78 => 45678). Must be greater than or equal to zero."""

    quantity: Optional[int] = UNSET
    """The quantity ordered."""

    externalid: Optional[str] = UNSET
    """The id of the product in the external service."""

    category: Optional[str] = UNSET
    """The category of the product."""

    sku: Optional[str] = UNSET
    """The SKU for the product"""

    description: Optional[str] = UNSET
    """The description of the product"""

    image_url: Optional[str] = Field(default=UNSET, alias="imageUrl")
    """An Image URL that displays an image of the product"""

    product_url: Optional[str] = Field(default=UNSET, alias="productUrl")
    """A URL linking to the product in your store"""


class OrderProductsEcomOrderDict(TypedDict):
    name: NotRequired[str]
    price: NotRequired[int]
    quantity: NotRequired[int]
    externalid: NotRequired[str]
    category: NotRequired[str]
    sku: NotRequired[str]
    description: NotRequired[str]
    image_url: NotRequired[str]
    product_url: NotRequired[str]

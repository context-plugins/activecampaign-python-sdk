from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrderProducts(SdkBaseModel):
    name: str
    """The name of the product"""

    price: int
    """The price of the product, in cents. (i.e. $456.78 => 45678). Must be greater than or equal to zero."""

    quantity: int
    """The quantity ordered."""

    externalid: str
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


class OrderProductsDict(TypedDict):
    name: str
    price: int
    quantity: int
    externalid: str
    category: NotRequired[str]
    sku: NotRequired[str]
    description: NotRequired[str]
    image_url: NotRequired[str]
    product_url: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel
from .order_discounts import OrderDiscounts, OrderDiscountsDict
from .order_products import OrderProducts, OrderProductsDict


class EcomOrder(SdkBaseModel):
    externalid: str
    """The id of the order in the external service. ONLY REQUIRED IF EXTERNALCHECKOUTID NOT INCLUDED."""

    externalcheckoutid: str
    """The id of the cart in the external service. ONLY REQUIRED IF EXTERNALID IS NOT INCLUDED."""

    source: int
    """The order source code. 0 - historical, 1 - real-time. Only real-time orders (source = 1) will show up on your
    Ecommerce Dashboard and trigger the “Makes a purchase” automation start, abandoned cart actions, customer
    conversions, or revenue attributions."""

    email: str
    """The email address of the customer who placed the order."""

    order_products: Optional[OrderProducts] = Field(default=UNSET, alias="orderProducts")
    total_price: int = Field(alias="totalPrice")
    """The total price of the order in cents, including tax and shipping charges. (i.e. $456.78 => 45678). Must be
    greater than or equal to zero."""

    shipping_amount: Optional[int] = Field(default=UNSET, alias="shippingAmount")
    """The total shipping amount in cents for the order"""

    tax_amount: Optional[int] = Field(default=UNSET, alias="taxAmount")
    """The total tax amount for the order in cents"""

    discount_amount: Optional[int] = Field(default=UNSET, alias="discountAmount")
    """The total discount amount for the order in cents"""

    currency: str
    """The currency of the order (3-digit ISO code, e.g., 'USD')."""

    connectionid: int
    """The id of the connection from which this order originated."""

    customerid: int
    """The id of the customer associated with this order."""

    order_url: Optional[str] = Field(default=UNSET, alias="orderUrl")
    """The URL for the order in the external service."""

    external_created_date: Date = Field(alias="externalCreatedDate")
    """The date the order was placed."""

    external_updated_date: Optional[str] = Field(default=UNSET, alias="externalUpdatedDate")
    """The date the order was updated."""

    abandoned_date: str = Field(alias="abandonedDate")
    """The date the cart was abandoned. REQUIRED ONLY IF INCLUDING EXTERNALCHECKOUTID."""

    shipping_method: Optional[str] = Field(default=UNSET, alias="shippingMethod")
    """The shipping method of the order."""

    order_number: Optional[str] = Field(default=UNSET, alias="orderNumber")
    """The order number. This can be different than the externalid."""

    order_discounts: Optional[OrderDiscounts] = Field(default=UNSET, alias="orderDiscounts")


class EcomOrderDict(TypedDict):
    externalid: str
    externalcheckoutid: str
    source: int
    email: str
    order_products: NotRequired[OrderProductsDict]
    total_price: int
    shipping_amount: NotRequired[int]
    tax_amount: NotRequired[int]
    discount_amount: NotRequired[int]
    currency: str
    connectionid: int
    customerid: int
    order_url: NotRequired[str]
    external_created_date: Date
    external_updated_date: NotRequired[str]
    abandoned_date: str
    shipping_method: NotRequired[str]
    order_number: NotRequired[str]
    order_discounts: NotRequired[OrderDiscountsDict]

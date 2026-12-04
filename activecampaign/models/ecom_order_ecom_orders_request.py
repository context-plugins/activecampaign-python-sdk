from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .order_discounts_ecom_order import OrderDiscountsEcomOrder, OrderDiscountsEcomOrderDict
from .order_products_ecom_order import OrderProductsEcomOrder, OrderProductsEcomOrderDict


class EcomOrderEcomOrdersRequest(SdkBaseModel):
    externalid: Optional[str] = UNSET
    """The id of the order in the external service. ONLY REQUIRED IF EXTERNALCHECKOUTID NOT INCLUDED."""

    externalcheckoutid: Optional[str] = UNSET
    """The id of the cart in the external service. ONLY REQUIRED IF EXTERNALID IS NOT INCLUDED."""

    email: Optional[str] = UNSET
    """The email address of the customer who placed the order."""

    order_products: Optional[OrderProductsEcomOrder] = Field(default=UNSET, alias="orderProducts")
    total_price: Optional[int] = Field(default=UNSET, alias="totalPrice")
    """The total price of the order in cents, including tax and shipping charges. (i.e. $456.78 => 45678). Must be
    greater than or equal to zero."""

    shipping_amount: Optional[int] = Field(default=UNSET, alias="shippingAmount")
    """The total shipping amount in cents for the order"""

    tax_amount: Optional[int] = Field(default=UNSET, alias="taxAmount")
    """The total tax amount for the order in cents"""

    discount_amount: Optional[int] = Field(default=UNSET, alias="discountAmount")
    """The total discount amount for the order in cents"""

    currency: Optional[str] = UNSET
    """The currency of the order (3-digit ISO code, e.g., 'USD')."""

    order_url: Optional[str] = Field(default=UNSET, alias="orderUrl")
    """The URL for the order in the external service."""

    external_updated_date: Optional[str] = Field(default=UNSET, alias="externalUpdatedDate")
    """The date the order was updated."""

    abandoned_date: Optional[str] = Field(default=UNSET, alias="abandonedDate")
    """The date the cart was abandoned. REQUIRED ONLY IF INCLUDING EXTERNALCHECKOUTID."""

    shipping_method: Optional[str] = Field(default=UNSET, alias="shippingMethod")
    """The shipping method of the order."""

    order_number: Optional[str] = Field(default=UNSET, alias="orderNumber")
    """The order number in your system. This can be different than the external ID."""

    order_discounts: Optional[OrderDiscountsEcomOrder] = Field(default=UNSET, alias="orderDiscounts")


class EcomOrderEcomOrdersRequestDict(TypedDict):
    externalid: NotRequired[str]
    externalcheckoutid: NotRequired[str]
    email: NotRequired[str]
    order_products: NotRequired[OrderProductsEcomOrderDict]
    total_price: NotRequired[int]
    shipping_amount: NotRequired[int]
    tax_amount: NotRequired[int]
    discount_amount: NotRequired[int]
    currency: NotRequired[str]
    order_url: NotRequired[str]
    external_updated_date: NotRequired[str]
    abandoned_date: NotRequired[str]
    shipping_method: NotRequired[str]
    order_number: NotRequired[str]
    order_discounts: NotRequired[OrderDiscountsEcomOrderDict]

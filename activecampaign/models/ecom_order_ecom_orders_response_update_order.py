from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_ecom_order import LinksEcomOrder, LinksEcomOrderDict


class EcomOrderEcomOrdersResponseUpdateOrder(SdkBaseModel):
    customerid: Optional[str] = UNSET
    connectionid: Optional[str] = UNSET
    state: Optional[str] = UNSET
    source: Optional[str] = UNSET
    externalid: Optional[str] = UNSET
    order_number: Optional[str] = Field(default=UNSET, alias="orderNumber")
    email: Optional[str] = UNSET
    total_price: int = Field(default=0, alias="totalPrice")
    discount_amount: int = Field(default=0, alias="discountAmount")
    shipping_amount: int = Field(default=0, alias="shippingAmount")
    tax_amount: int = Field(default=0, alias="taxAmount")
    total_products: int = Field(default=0, alias="totalProducts")
    currency: Optional[str] = UNSET
    shipping_method: Optional[str] = Field(default=UNSET, alias="shippingMethod")
    order_url: Optional[str] = Field(default=UNSET, alias="orderUrl")
    external_created_date: Optional[str] = Field(default=UNSET, alias="externalCreatedDate")
    external_updated_date: Optional[str] = Field(default=UNSET, alias="externalUpdatedDate")
    created_date: Optional[str] = Field(default=UNSET, alias="createdDate")
    updated_date: Optional[str] = Field(default=UNSET, alias="updatedDate")
    order_products: Optional[list[str]] = Field(default=UNSET, alias="orderProducts")
    order_discounts: Optional[list[str]] = Field(default=UNSET, alias="orderDiscounts")
    customer: Optional[str] = UNSET
    order_date: Optional[str] = Field(default=UNSET, alias="orderDate")
    tstamp: Optional[str] = UNSET
    links: Optional[LinksEcomOrder] = UNSET
    id: Optional[str] = UNSET
    connection: Optional[str] = UNSET


class EcomOrderEcomOrdersResponseUpdateOrderDict(TypedDict):
    customerid: NotRequired[str]
    connectionid: NotRequired[str]
    state: NotRequired[str]
    source: NotRequired[str]
    externalid: NotRequired[str]
    order_number: NotRequired[str]
    email: NotRequired[str]
    total_price: NotRequired[int]
    discount_amount: NotRequired[int]
    shipping_amount: NotRequired[int]
    tax_amount: NotRequired[int]
    total_products: NotRequired[int]
    currency: NotRequired[str]
    shipping_method: NotRequired[str]
    order_url: NotRequired[str]
    external_created_date: NotRequired[str]
    external_updated_date: NotRequired[str]
    created_date: NotRequired[str]
    updated_date: NotRequired[str]
    order_products: NotRequired[list[str]]
    order_discounts: NotRequired[list[str]]
    customer: NotRequired[str]
    order_date: NotRequired[str]
    tstamp: NotRequired[str]
    links: NotRequired[LinksEcomOrderDict]
    id: NotRequired[str]
    connection: NotRequired[str]

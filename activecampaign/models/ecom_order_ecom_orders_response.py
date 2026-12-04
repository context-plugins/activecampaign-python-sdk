from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_ecom_order import LinksEcomOrder, LinksEcomOrderDict


class EcomOrderEcomOrdersResponse(SdkBaseModel):
    externalid: Optional[str] = UNSET
    source: Optional[str] = UNSET
    email: Optional[str] = UNSET
    currency: Optional[str] = UNSET
    connectionid: Optional[str] = UNSET
    customerid: Optional[str] = UNSET
    order_url: Optional[str] = Field(default=UNSET, alias="orderUrl")
    shipping_method: Optional[str] = Field(default=UNSET, alias="shippingMethod")
    total_price: int = Field(default=0, alias="totalPrice")
    shipping_amount: int = Field(default=0, alias="shippingAmount")
    tax_amount: int = Field(default=0, alias="taxAmount")
    discount_amount: int = Field(default=0, alias="discountAmount")
    external_created_date: Optional[str] = Field(default=UNSET, alias="externalCreatedDate")
    total_products: int = Field(default=0, alias="totalProducts")
    created_date: Optional[str] = Field(default=UNSET, alias="createdDate")
    updated_date: Optional[str] = Field(default=UNSET, alias="updatedDate")
    state: int = 0
    connection: Optional[str] = UNSET
    order_products: Optional[list[str]] = Field(default=UNSET, alias="orderProducts")
    order_discounts: Optional[list[str]] = Field(default=UNSET, alias="orderDiscounts")
    customer: Optional[str] = UNSET
    order_date: Optional[str] = Field(default=UNSET, alias="orderDate")
    tstamp: Optional[str] = UNSET
    links: Optional[LinksEcomOrder] = UNSET
    id: Optional[str] = UNSET


class EcomOrderEcomOrdersResponseDict(TypedDict):
    externalid: NotRequired[str]
    source: NotRequired[str]
    email: NotRequired[str]
    currency: NotRequired[str]
    connectionid: NotRequired[str]
    customerid: NotRequired[str]
    order_url: NotRequired[str]
    shipping_method: NotRequired[str]
    total_price: NotRequired[int]
    shipping_amount: NotRequired[int]
    tax_amount: NotRequired[int]
    discount_amount: NotRequired[int]
    external_created_date: NotRequired[str]
    total_products: NotRequired[int]
    created_date: NotRequired[str]
    updated_date: NotRequired[str]
    state: NotRequired[int]
    connection: NotRequired[str]
    order_products: NotRequired[list[str]]
    order_discounts: NotRequired[list[str]]
    customer: NotRequired[str]
    order_date: NotRequired[str]
    tstamp: NotRequired[str]
    links: NotRequired[LinksEcomOrderDict]
    id: NotRequired[str]

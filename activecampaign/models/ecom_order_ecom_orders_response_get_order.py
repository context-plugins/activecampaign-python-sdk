from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_ecom_order import LinksEcomOrder, LinksEcomOrderDict


class EcomOrderEcomOrdersResponseGetOrder(SdkBaseModel):
    customerid: Optional[str] = UNSET
    connectionid: Optional[str] = UNSET
    state: Optional[str] = UNSET
    source: Optional[str] = UNSET
    externalid: Optional[str] = UNSET
    externalcheckoutid: Optional[Any] = UNSET
    order_number: Optional[str] = Field(default=UNSET, alias="orderNumber")
    email: Optional[str] = UNSET
    total_price: Optional[str] = Field(default=UNSET, alias="totalPrice")
    discount_amount: Optional[str] = Field(default=UNSET, alias="discountAmount")
    shipping_amount: Optional[str] = Field(default=UNSET, alias="shippingAmount")
    tax_amount: Optional[str] = Field(default=UNSET, alias="taxAmount")
    total_products: Optional[str] = Field(default=UNSET, alias="totalProducts")
    currency: Optional[str] = UNSET
    shipping_method: Optional[str] = Field(default=UNSET, alias="shippingMethod")
    order_url: Optional[str] = Field(default=UNSET, alias="orderUrl")
    external_created_date: Optional[str] = Field(default=UNSET, alias="externalCreatedDate")
    external_updated_date: Optional[str] = Field(default=UNSET, alias="externalUpdatedDate")
    abandoned_date: Optional[Any] = Field(default=UNSET, alias="abandonedDate")
    created_date: Optional[str] = Field(default=UNSET, alias="createdDate")
    updated_date: Optional[str] = Field(default=UNSET, alias="updatedDate")
    order_date: Optional[str] = Field(default=UNSET, alias="orderDate")
    tstamp: Optional[str] = UNSET
    links: Optional[LinksEcomOrder] = UNSET
    id: Optional[str] = UNSET
    connection: Optional[str] = UNSET
    customer: Optional[str] = UNSET


class EcomOrderEcomOrdersResponseGetOrderDict(TypedDict):
    customerid: NotRequired[str]
    connectionid: NotRequired[str]
    state: NotRequired[str]
    source: NotRequired[str]
    externalid: NotRequired[str]
    externalcheckoutid: NotRequired[Any]
    order_number: NotRequired[str]
    email: NotRequired[str]
    total_price: NotRequired[str]
    discount_amount: NotRequired[str]
    shipping_amount: NotRequired[str]
    tax_amount: NotRequired[str]
    total_products: NotRequired[str]
    currency: NotRequired[str]
    shipping_method: NotRequired[str]
    order_url: NotRequired[str]
    external_created_date: NotRequired[str]
    external_updated_date: NotRequired[str]
    abandoned_date: NotRequired[Any]
    created_date: NotRequired[str]
    updated_date: NotRequired[str]
    order_date: NotRequired[str]
    tstamp: NotRequired[str]
    links: NotRequired[LinksEcomOrderDict]
    id: NotRequired[str]
    connection: NotRequired[str]
    customer: NotRequired[str]

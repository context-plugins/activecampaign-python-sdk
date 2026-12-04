from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_ecom_order_product import LinksEcomOrderProduct, LinksEcomOrderProductDict


class EcomOrderProductWithOrderid(SdkBaseModel):
    orderid: Optional[str] = UNSET
    connectionid: Optional[str] = UNSET
    externalid: Optional[str] = UNSET
    sku: Optional[str] = UNSET
    name: Optional[str] = UNSET
    description: Optional[str] = UNSET
    price: Optional[str] = UNSET
    quantity: Optional[str] = UNSET
    category: Optional[str] = UNSET
    image_url: Optional[str] = Field(default=UNSET, alias="imageUrl")
    product_url: Optional[str] = Field(default=UNSET, alias="productUrl")
    created_date: Optional[str] = Field(default=UNSET, alias="createdDate")
    updated_date: Optional[str] = Field(default=UNSET, alias="updatedDate")
    tstamp: Optional[str] = UNSET
    links: Optional[LinksEcomOrderProduct] = UNSET
    id: Optional[str] = UNSET
    ecom_order: Optional[str] = Field(default=UNSET, alias="ecomOrder")


class EcomOrderProductWithOrderidDict(TypedDict):
    orderid: NotRequired[str]
    connectionid: NotRequired[str]
    externalid: NotRequired[str]
    sku: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    price: NotRequired[str]
    quantity: NotRequired[str]
    category: NotRequired[str]
    image_url: NotRequired[str]
    product_url: NotRequired[str]
    created_date: NotRequired[str]
    updated_date: NotRequired[str]
    tstamp: NotRequired[str]
    links: NotRequired[LinksEcomOrderProductDict]
    id: NotRequired[str]
    ecom_order: NotRequired[str]

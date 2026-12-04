from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection import Connection, ConnectionDict
from .ecom_order_discount import EcomOrderDiscount, EcomOrderDiscountDict
from .ecom_order_ecom_orders_response import EcomOrderEcomOrdersResponse, EcomOrderEcomOrdersResponseDict
from .ecom_order_product import EcomOrderProduct, EcomOrderProductDict


class EcomOrdersResponse(SdkBaseModel):
    connections: Optional[list[Connection]] = UNSET
    ecom_order_products: Optional[list[EcomOrderProduct]] = Field(default=UNSET, alias="ecomOrderProducts")
    ecom_order_discounts: Optional[list[EcomOrderDiscount]] = Field(default=UNSET, alias="ecomOrderDiscounts")
    ecom_order: Optional[EcomOrderEcomOrdersResponse] = Field(default=UNSET, alias="ecomOrder")


class EcomOrdersResponseDict(TypedDict):
    connections: NotRequired[list[ConnectionDict]]
    ecom_order_products: NotRequired[list[EcomOrderProductDict]]
    ecom_order_discounts: NotRequired[list[EcomOrderDiscountDict]]
    ecom_order: NotRequired[EcomOrderEcomOrdersResponseDict]

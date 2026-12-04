from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecom_order_discount import EcomOrderDiscount, EcomOrderDiscountDict
from .ecom_order_ecom_orders_response_update_order import (
    EcomOrderEcomOrdersResponseUpdateOrder,
    EcomOrderEcomOrdersResponseUpdateOrderDict,
)
from .ecom_order_product_with_orderid import EcomOrderProductWithOrderid, EcomOrderProductWithOrderidDict


class EcomOrdersResponseUpdateOrder(SdkBaseModel):
    ecom_order_products: Optional[list[EcomOrderProductWithOrderid]] = Field(default=UNSET, alias="ecomOrderProducts")
    ecom_order_discounts: Optional[list[EcomOrderDiscount]] = Field(default=UNSET, alias="ecomOrderDiscounts")
    ecom_order: Optional[EcomOrderEcomOrdersResponseUpdateOrder] = Field(default=UNSET, alias="ecomOrder")


class EcomOrdersResponseUpdateOrderDict(TypedDict):
    ecom_order_products: NotRequired[list[EcomOrderProductWithOrderidDict]]
    ecom_order_discounts: NotRequired[list[EcomOrderDiscountDict]]
    ecom_order: NotRequired[EcomOrderEcomOrdersResponseUpdateOrderDict]

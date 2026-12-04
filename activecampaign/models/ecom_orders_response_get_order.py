from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecom_order_ecom_orders_response_get_order import (
    EcomOrderEcomOrdersResponseGetOrder,
    EcomOrderEcomOrdersResponseGetOrderDict,
)


class EcomOrdersResponseGetOrder(SdkBaseModel):
    ecom_order: Optional[EcomOrderEcomOrdersResponseGetOrder] = Field(default=UNSET, alias="ecomOrder")


class EcomOrdersResponseGetOrderDict(TypedDict):
    ecom_order: NotRequired[EcomOrderEcomOrdersResponseGetOrderDict]

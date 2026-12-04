from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecom_order_ecom_orders_request import EcomOrderEcomOrdersRequest, EcomOrderEcomOrdersRequestDict


class EcomOrdersRequestUpdateOrder(SdkBaseModel):
    ecom_order: Optional[EcomOrderEcomOrdersRequest] = Field(default=UNSET, alias="ecomOrder")


class EcomOrdersRequestUpdateOrderDict(TypedDict):
    ecom_order: NotRequired[EcomOrderEcomOrdersRequestDict]

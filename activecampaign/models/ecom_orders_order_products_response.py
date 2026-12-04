from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecom_order_product_with_orderid import EcomOrderProductWithOrderid, EcomOrderProductWithOrderidDict


class EcomOrdersOrderProductsResponse(SdkBaseModel):
    ecom_order_products: Optional[list[EcomOrderProductWithOrderid]] = Field(default=UNSET, alias="ecomOrderProducts")


class EcomOrdersOrderProductsResponseDict(TypedDict):
    ecom_order_products: NotRequired[list[EcomOrderProductWithOrderidDict]]

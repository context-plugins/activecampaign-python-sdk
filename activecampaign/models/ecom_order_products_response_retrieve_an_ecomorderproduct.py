from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecom_order_product_with_orderid import EcomOrderProductWithOrderid, EcomOrderProductWithOrderidDict


class EcomOrderProductsResponseRetrieveAnEcomorderproduct(SdkBaseModel):
    ecom_order_product: Optional[EcomOrderProductWithOrderid] = Field(default=UNSET, alias="ecomOrderProduct")


class EcomOrderProductsResponseRetrieveAnEcomorderproductDict(TypedDict):
    ecom_order_product: NotRequired[EcomOrderProductWithOrderidDict]

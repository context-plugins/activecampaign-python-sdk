from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecom_order import EcomOrder, EcomOrderDict


class EcomOrdersRequest(SdkBaseModel):
    ecom_order: Optional[EcomOrder] = Field(default=UNSET, alias="ecomOrder")


class EcomOrdersRequestDict(TypedDict):
    ecom_order: NotRequired[EcomOrderDict]

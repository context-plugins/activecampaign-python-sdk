from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksEcomOrder(SdkBaseModel):
    connection: Optional[str] = UNSET
    customer: Optional[str] = UNSET
    order_products: Optional[str] = Field(default=UNSET, alias="orderProducts")
    order_discounts: Optional[str] = Field(default=UNSET, alias="orderDiscounts")
    order_activities: Optional[str] = Field(default=UNSET, alias="orderActivities")


class LinksEcomOrderDict(TypedDict):
    connection: NotRequired[str]
    customer: NotRequired[str]
    order_products: NotRequired[str]
    order_discounts: NotRequired[str]
    order_activities: NotRequired[str]

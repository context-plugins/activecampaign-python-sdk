from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OrderDiscountsEcomOrder(SdkBaseModel):
    name: Optional[str] = UNSET
    """The discount code or name of the discount"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of discount, either 'order' for discount on the order, or 'shipping' for free shipping."""

    discount_amount: Optional[str] = Field(default=UNSET, alias="discountAmount")
    """The amount of the discount in cents."""


class OrderDiscountsEcomOrderDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    discount_amount: NotRequired[str]

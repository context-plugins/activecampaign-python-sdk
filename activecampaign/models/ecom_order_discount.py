from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EcomOrderDiscount(SdkBaseModel):
    name: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    orderid: Optional[str] = UNSET
    discount_amount: Optional[str] = Field(default=UNSET, alias="discountAmount")
    id: Optional[str] = UNSET
    created_date: Optional[str] = Field(default=UNSET, alias="createdDate")
    updated_date: Optional[str] = Field(default=UNSET, alias="updatedDate")


class EcomOrderDiscountDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    orderid: NotRequired[str]
    discount_amount: NotRequired[str]
    id: NotRequired[str]
    created_date: NotRequired[str]
    updated_date: NotRequired[str]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecom_customer import EcomCustomer, EcomCustomerDict


class EcomCustomersRequest(SdkBaseModel):
    ecom_customer: Optional[EcomCustomer] = Field(default=UNSET, alias="ecomCustomer")


class EcomCustomersRequestDict(TypedDict):
    ecom_customer: NotRequired[EcomCustomerDict]

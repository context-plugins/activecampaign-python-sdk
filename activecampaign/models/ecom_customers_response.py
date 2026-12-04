from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecom_customer_ecom_customers_response import (
    EcomCustomerEcomCustomersResponse,
    EcomCustomerEcomCustomersResponseDict,
)


class EcomCustomersResponse(SdkBaseModel):
    ecom_customer: Optional[EcomCustomerEcomCustomersResponse] = Field(default=UNSET, alias="ecomCustomer")


class EcomCustomersResponseDict(TypedDict):
    ecom_customer: NotRequired[EcomCustomerEcomCustomersResponseDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecom_customer_with_total_revenue import EcomCustomerWithTotalRevenue, EcomCustomerWithTotalRevenueDict


class EcomCustomersResponseUpdateCustomer(SdkBaseModel):
    ecom_customer: Optional[EcomCustomerWithTotalRevenue] = Field(default=UNSET, alias="ecomCustomer")


class EcomCustomersResponseUpdateCustomerDict(TypedDict):
    ecom_customer: NotRequired[EcomCustomerWithTotalRevenueDict]

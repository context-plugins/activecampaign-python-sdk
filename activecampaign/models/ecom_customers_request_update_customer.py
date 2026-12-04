from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecom_customer_ecom_customers_request import EcomCustomerEcomCustomersRequest, EcomCustomerEcomCustomersRequestDict


class EcomCustomersRequestUpdateCustomer(SdkBaseModel):
    ecom_customer: Optional[EcomCustomerEcomCustomersRequest] = Field(default=UNSET, alias="ecomCustomer")


class EcomCustomersRequestUpdateCustomerDict(TypedDict):
    ecom_customer: NotRequired[EcomCustomerEcomCustomersRequestDict]

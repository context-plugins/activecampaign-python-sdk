from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecom_customer_ecom_customers_response_get_customer import (
    EcomCustomerEcomCustomersResponseGetCustomer,
    EcomCustomerEcomCustomersResponseGetCustomerDict,
)


class EcomCustomersResponseGetCustomer(SdkBaseModel):
    ecom_customer: Optional[EcomCustomerEcomCustomersResponseGetCustomer] = Field(default=UNSET, alias="ecomCustomer")


class EcomCustomersResponseGetCustomerDict(TypedDict):
    ecom_customer: NotRequired[EcomCustomerEcomCustomersResponseGetCustomerDict]

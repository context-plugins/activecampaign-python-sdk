from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecom_customer_with_total_revenue import EcomCustomerWithTotalRevenue, EcomCustomerWithTotalRevenueDict
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class EcomCustomersResponseListAllCustomers(SdkBaseModel):
    ecom_customers: Optional[list[EcomCustomerWithTotalRevenue]] = Field(default=UNSET, alias="ecomCustomers")
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class EcomCustomersResponseListAllCustomersDict(TypedDict):
    ecom_customers: NotRequired[list[EcomCustomerWithTotalRevenueDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

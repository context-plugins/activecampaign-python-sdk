from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_ecommerce_api import (
    LinksActiveCampaignApiV3EcommerceApi,
    LinksActiveCampaignApiV3EcommerceApiDict,
)


class EcomCustomerEcomCustomersResponseGetCustomer(SdkBaseModel):
    connectionid: Optional[str] = UNSET
    externalid: Optional[str] = UNSET
    email: Optional[str] = UNSET
    total_revenue: Optional[str] = Field(default=UNSET, alias="totalRevenue")
    total_orders: Optional[str] = Field(default=UNSET, alias="totalOrders")
    total_products: Optional[str] = Field(default=UNSET, alias="totalProducts")
    avg_revenue_per_order: Optional[str] = Field(default=UNSET, alias="avgRevenuePerOrder")
    avg_product_category: Optional[str] = Field(default=UNSET, alias="avgProductCategory")
    tstamp: Optional[str] = UNSET
    accepts_marketing: Optional[str] = Field(default=UNSET, alias="acceptsMarketing")
    links: Optional[LinksActiveCampaignApiV3EcommerceApi] = UNSET
    id: Optional[str] = UNSET
    connection: Optional[str] = UNSET


class EcomCustomerEcomCustomersResponseGetCustomerDict(TypedDict):
    connectionid: NotRequired[str]
    externalid: NotRequired[str]
    email: NotRequired[str]
    total_revenue: NotRequired[str]
    total_orders: NotRequired[str]
    total_products: NotRequired[str]
    avg_revenue_per_order: NotRequired[str]
    avg_product_category: NotRequired[str]
    tstamp: NotRequired[str]
    accepts_marketing: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3EcommerceApiDict]
    id: NotRequired[str]
    connection: NotRequired[str]

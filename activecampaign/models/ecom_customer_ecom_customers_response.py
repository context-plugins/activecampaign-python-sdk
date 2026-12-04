from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_ecommerce_api import (
    LinksActiveCampaignApiV3EcommerceApi,
    LinksActiveCampaignApiV3EcommerceApiDict,
)


class EcomCustomerEcomCustomersResponse(SdkBaseModel):
    connectionid: Optional[str] = UNSET
    externalid: Optional[str] = UNSET
    email: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3EcommerceApi] = UNSET
    id: Optional[str] = UNSET
    connection: Optional[str] = UNSET


class EcomCustomerEcomCustomersResponseDict(TypedDict):
    connectionid: NotRequired[str]
    externalid: NotRequired[str]
    email: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3EcommerceApiDict]
    id: NotRequired[str]
    connection: NotRequired[str]

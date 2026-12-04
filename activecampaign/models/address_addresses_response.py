from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_addresses_api import (
    LinksActiveCampaignApiV3AddressesApi,
    LinksActiveCampaignApiV3AddressesApiDict,
)


class AddressAddressesResponse(SdkBaseModel):
    company_name: Optional[str] = Field(default=UNSET, alias="companyName")
    address1: Optional[str] = UNSET
    country: int = 0
    links: Optional[LinksActiveCampaignApiV3AddressesApi] = UNSET
    id: Optional[str] = UNSET


class AddressAddressesResponseDict(TypedDict):
    company_name: NotRequired[str]
    address1: NotRequired[str]
    country: NotRequired[int]
    links: NotRequired[LinksActiveCampaignApiV3AddressesApiDict]
    id: NotRequired[str]

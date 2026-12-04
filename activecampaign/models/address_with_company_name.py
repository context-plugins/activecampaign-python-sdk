from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_addresses_api import (
    LinksActiveCampaignApiV3AddressesApi,
    LinksActiveCampaignApiV3AddressesApiDict,
)


class AddressWithCompanyName(SdkBaseModel):
    company_name: Optional[str] = Field(default=UNSET, alias="companyName")
    address1: Optional[str] = UNSET
    address2: Optional[str] = UNSET
    city: Optional[str] = UNSET
    state: Optional[str] = UNSET
    district: Optional[str] = UNSET
    zip: Optional[str] = UNSET
    country: Optional[str] = UNSET
    allgroup: Optional[str] = UNSET
    is_default: Optional[str] = Field(default=UNSET, alias="isDefault")
    links: Optional[LinksActiveCampaignApiV3AddressesApi] = UNSET
    id: Optional[str] = UNSET


class AddressWithCompanyNameDict(TypedDict):
    company_name: NotRequired[str]
    address1: NotRequired[str]
    address2: NotRequired[str]
    city: NotRequired[str]
    state: NotRequired[str]
    district: NotRequired[str]
    zip: NotRequired[str]
    country: NotRequired[str]
    allgroup: NotRequired[str]
    is_default: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3AddressesApiDict]
    id: NotRequired[str]

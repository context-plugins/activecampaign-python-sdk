from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_with_company_name import AddressWithCompanyName, AddressWithCompanyNameDict
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class AddressesResponseListAllAddresses(SdkBaseModel):
    addresses: Optional[list[AddressWithCompanyName]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class AddressesResponseListAllAddressesDict(TypedDict):
    addresses: NotRequired[list[AddressWithCompanyNameDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

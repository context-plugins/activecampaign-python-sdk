from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3AddressesApi(SdkBaseModel):
    address_group: Optional[str] = Field(default=UNSET, alias="addressGroup")
    address_list: Optional[str] = Field(default=UNSET, alias="addressList")
    forms: Optional[str] = UNSET


class LinksActiveCampaignApiV3AddressesApiDict(TypedDict):
    address_group: NotRequired[str]
    address_list: NotRequired[str]
    forms: NotRequired[str]

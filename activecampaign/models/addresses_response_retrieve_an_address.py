from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_with_company_name import AddressWithCompanyName, AddressWithCompanyNameDict


class AddressesResponseRetrieveAnAddress(SdkBaseModel):
    address: Optional[AddressWithCompanyName] = UNSET


class AddressesResponseRetrieveAnAddressDict(TypedDict):
    address: NotRequired[AddressWithCompanyNameDict]

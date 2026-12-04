from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_addresses_response import AddressAddressesResponse, AddressAddressesResponseDict


class AddressesResponse(SdkBaseModel):
    address: Optional[AddressAddressesResponse] = UNSET


class AddressesResponseDict(TypedDict):
    address: NotRequired[AddressAddressesResponseDict]

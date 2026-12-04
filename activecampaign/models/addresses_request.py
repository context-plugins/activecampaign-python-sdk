from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address import Address, AddressDict


class AddressesRequest(SdkBaseModel):
    address: Optional[Address] = UNSET


class AddressesRequestDict(TypedDict):
    address: NotRequired[AddressDict]

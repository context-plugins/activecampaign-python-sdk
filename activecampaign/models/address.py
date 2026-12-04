from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Address(SdkBaseModel):
    groupid: Optional[int] = UNSET
    global_: Optional[str] = Field(default=UNSET, alias="global")
    company_name: str
    address_1: str
    address_2: Optional[str] = UNSET
    city: Optional[str] = UNSET
    state: Optional[str] = UNSET
    zip: Optional[str] = UNSET
    district: Optional[str] = UNSET
    """(Optional for countries that use it)"""

    country: str
    """Accepts a (2) two character string - country code (eg 'US', 'CA', 'MX')"""

    allgroup: Optional[int] = UNSET
    is_default: Optional[bool] = UNSET
    """Indicates default address"""


class AddressDict(TypedDict):
    groupid: NotRequired[int]
    global_: NotRequired[str]
    company_name: str
    address_1: str
    address_2: NotRequired[str]
    city: NotRequired[str]
    state: NotRequired[str]
    zip: NotRequired[str]
    district: NotRequired[str]
    country: str
    allgroup: NotRequired[int]
    is_default: NotRequired[bool]

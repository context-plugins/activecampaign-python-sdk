from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddressLists404ErrorDeleteAnAddresslist(SdkBaseModel):
    message: Optional[str] = UNSET


class AddressLists404ErrorDeleteAnAddresslistDict(TypedDict):
    message: NotRequired[str]

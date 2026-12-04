from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsGeoIps404ErrorRetrieveContactGeoIps(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsGeoIps404ErrorRetrieveContactGeoIpsDict(TypedDict):
    message: NotRequired[str]

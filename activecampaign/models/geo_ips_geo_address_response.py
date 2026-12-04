from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .geo_address import GeoAddress, GeoAddressDict


class GeoIpsGeoAddressResponse(SdkBaseModel):
    geo_address: Optional[GeoAddress] = Field(default=UNSET, alias="geoAddress")


class GeoIpsGeoAddressResponseDict(TypedDict):
    geo_address: NotRequired[GeoAddressDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .geo_ip import GeoIp, GeoIpDict


class ContactsGeoIpsResponse(SdkBaseModel):
    geo_ips: Optional[list[GeoIp]] = Field(default=UNSET, alias="geoIps")


class ContactsGeoIpsResponseDict(TypedDict):
    geo_ips: NotRequired[list[GeoIpDict]]

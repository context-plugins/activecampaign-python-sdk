from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_geo_ip import LinksGeoIp, LinksGeoIpDict


class GeoIp(SdkBaseModel):
    contact: Optional[str] = UNSET
    campaignid: Optional[str] = UNSET
    messageid: Optional[str] = UNSET
    geoaddrid: Optional[str] = UNSET
    ip4: Optional[str] = UNSET
    tstamp: Optional[str] = UNSET
    geo_address: Optional[str] = Field(default=UNSET, alias="geoAddress")
    links: Optional[LinksGeoIp] = UNSET
    id: Optional[str] = UNSET


class GeoIpDict(TypedDict):
    contact: NotRequired[str]
    campaignid: NotRequired[str]
    messageid: NotRequired[str]
    geoaddrid: NotRequired[str]
    ip4: NotRequired[str]
    tstamp: NotRequired[str]
    geo_address: NotRequired[str]
    links: NotRequired[LinksGeoIpDict]
    id: NotRequired[str]

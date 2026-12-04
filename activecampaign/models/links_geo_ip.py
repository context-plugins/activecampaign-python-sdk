from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksGeoIp(SdkBaseModel):
    geo_address: Optional[str] = Field(default=UNSET, alias="geoAddress")


class LinksGeoIpDict(TypedDict):
    geo_address: NotRequired[str]

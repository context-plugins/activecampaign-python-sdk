from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GeoAddress(SdkBaseModel):
    ip4: Optional[str] = UNSET
    country2: Optional[str] = UNSET
    country: Optional[str] = UNSET
    state: Optional[str] = UNSET
    city: Optional[str] = UNSET
    zip: Optional[str] = UNSET
    area: Optional[str] = UNSET
    lat: Optional[str] = UNSET
    lon: Optional[str] = UNSET
    tz: Optional[str] = UNSET
    tstamp: Optional[str] = UNSET
    links: Optional[list[Any]] = UNSET
    id: Optional[str] = UNSET


class GeoAddressDict(TypedDict):
    ip4: NotRequired[str]
    country2: NotRequired[str]
    country: NotRequired[str]
    state: NotRequired[str]
    city: NotRequired[str]
    zip: NotRequired[str]
    area: NotRequired[str]
    lat: NotRequired[str]
    lon: NotRequired[str]
    tz: NotRequired[str]
    tstamp: NotRequired[str]
    links: NotRequired[list[Any]]
    id: NotRequired[str]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class LocationMessage(SdkBaseModel):
    address: str
    latitude: float
    longitude: float
    place_name: OptionalNullable[str] = UNSET
    place_url: OptionalNullable[str] = UNSET
    map_screenshot_url: OptionalNullable[str] = UNSET


class LocationMessageDict(TypedDict):
    address: str
    latitude: float
    longitude: float
    place_name: NotRequired[str | None]
    place_url: NotRequired[str | None]
    map_screenshot_url: NotRequired[str | None]

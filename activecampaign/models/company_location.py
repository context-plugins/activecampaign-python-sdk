from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CompanyLocation(SdkBaseModel):
    city: Optional[str] = UNSET
    country: Optional[str] = UNSET
    country_code: Optional[str] = Field(default=UNSET, alias="countryCode")
    region: Optional[str] = UNSET
    state: Optional[str] = UNSET
    subregion: Optional[str] = UNSET


class CompanyLocationDict(TypedDict):
    city: NotRequired[str]
    country: NotRequired[str]
    country_code: NotRequired[str]
    region: NotRequired[str]
    state: NotRequired[str]
    subregion: NotRequired[str]

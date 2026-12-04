from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactDatum(SdkBaseModel):
    contact: Optional[str] = UNSET
    tstamp: Optional[str] = UNSET
    geo_tstamp: Optional[Any] = Field(default=UNSET, alias="geoTstamp")
    geo_ip4: Optional[str] = Field(default=UNSET, alias="geoIp4")
    geo_country2: Optional[str] = Field(default=UNSET, alias="geoCountry2")
    geo_country: Optional[str] = UNSET
    geo_state: Optional[str] = Field(default=UNSET, alias="geoState")
    geo_city: Optional[str] = Field(default=UNSET, alias="geoCity")
    geo_zip: Optional[str] = Field(default=UNSET, alias="geoZip")
    geo_area: Optional[str] = Field(default=UNSET, alias="geoArea")
    geo_lat: Optional[str] = Field(default=UNSET, alias="geoLat")
    geo_lon: Optional[str] = Field(default=UNSET, alias="geoLon")
    geo_tz: Optional[str] = Field(default=UNSET, alias="geoTz")
    geo_tz_offset: Optional[str] = Field(default=UNSET, alias="geoTzOffset")
    ga_campaign_source: Optional[str] = UNSET
    ga_campaign_name: Optional[str] = UNSET
    ga_campaign_medium: Optional[str] = UNSET
    ga_campaign_term: Optional[str] = UNSET
    ga_campaign_content: Optional[str] = UNSET
    ga_campaign_customsegment: Optional[str] = UNSET
    ga_first_visit: Optional[Any] = UNSET
    ga_times_visited: Optional[str] = UNSET
    fb_id: Optional[str] = UNSET
    fb_name: Optional[str] = UNSET
    tw_id: Optional[str] = UNSET
    created_timestamp: Optional[str] = UNSET
    updated_timestamp: Optional[str] = UNSET
    created_by: Optional[str] = UNSET
    updated_by: Optional[str] = UNSET
    links: Optional[list[Any]] = UNSET
    id: Optional[str] = UNSET


class ContactDatumDict(TypedDict):
    contact: NotRequired[str]
    tstamp: NotRequired[str]
    geo_tstamp: NotRequired[Any]
    geo_ip4: NotRequired[str]
    geo_country2: NotRequired[str]
    geo_country: NotRequired[str]
    geo_state: NotRequired[str]
    geo_city: NotRequired[str]
    geo_zip: NotRequired[str]
    geo_area: NotRequired[str]
    geo_lat: NotRequired[str]
    geo_lon: NotRequired[str]
    geo_tz: NotRequired[str]
    geo_tz_offset: NotRequired[str]
    ga_campaign_source: NotRequired[str]
    ga_campaign_name: NotRequired[str]
    ga_campaign_medium: NotRequired[str]
    ga_campaign_term: NotRequired[str]
    ga_campaign_content: NotRequired[str]
    ga_campaign_customsegment: NotRequired[str]
    ga_first_visit: NotRequired[Any]
    ga_times_visited: NotRequired[str]
    fb_id: NotRequired[str]
    fb_name: NotRequired[str]
    tw_id: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    created_by: NotRequired[str]
    updated_by: NotRequired[str]
    links: NotRequired[list[Any]]
    id: NotRequired[str]

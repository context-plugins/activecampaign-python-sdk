from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .site_tracking import SiteTracking, SiteTrackingDict


class SiteTrackingResponse(SdkBaseModel):
    site_tracking: Optional[SiteTracking] = Field(default=UNSET, alias="siteTracking")


class SiteTrackingResponseDict(TypedDict):
    site_tracking: NotRequired[SiteTrackingDict]

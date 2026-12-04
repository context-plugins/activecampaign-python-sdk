from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .site_tracking_site_tracking_request import SiteTrackingSiteTrackingRequest, SiteTrackingSiteTrackingRequestDict


class SiteTrackingRequest(SdkBaseModel):
    site_tracking: Optional[SiteTrackingSiteTrackingRequest] = Field(default=UNSET, alias="siteTracking")


class SiteTrackingRequestDict(TypedDict):
    site_tracking: NotRequired[SiteTrackingSiteTrackingRequestDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_prism_url_whitelistings_response import (
    MetaPrismUrlWhitelistingsResponse,
    MetaPrismUrlWhitelistingsResponseDict,
)
from .site_tracking_domain import SiteTrackingDomain, SiteTrackingDomainDict


class PrismUrlWhitelistingsResponse(SdkBaseModel):
    site_tracking_domains: Optional[list[SiteTrackingDomain]] = Field(default=UNSET, alias="siteTrackingDomains")
    meta: Optional[MetaPrismUrlWhitelistingsResponse] = UNSET


class PrismUrlWhitelistingsResponseDict(TypedDict):
    site_tracking_domains: NotRequired[list[SiteTrackingDomainDict]]
    meta: NotRequired[MetaPrismUrlWhitelistingsResponseDict]

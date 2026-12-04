from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_campaigns_links_response import LinksCampaignsLinksResponse, LinksCampaignsLinksResponseDict


class CampaignsLinksResponse(SdkBaseModel):
    links: Optional[list[LinksCampaignsLinksResponse]] = UNSET


class CampaignsLinksResponseDict(TypedDict):
    links: NotRequired[list[LinksCampaignsLinksResponseDict]]

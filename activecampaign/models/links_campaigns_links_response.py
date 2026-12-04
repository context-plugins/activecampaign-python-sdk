from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_links_campaigns_links_response import LinksLinksCampaignsLinksResponse, LinksLinksCampaignsLinksResponseDict


class LinksCampaignsLinksResponse(SdkBaseModel):
    campaignid: Optional[str] = UNSET
    messageid: Optional[str] = UNSET
    link: Optional[str] = UNSET
    name: Optional[str] = UNSET
    ref: Optional[str] = UNSET
    tracked: Optional[str] = UNSET
    links: Optional[LinksLinksCampaignsLinksResponse] = UNSET
    id: Optional[str] = UNSET
    campaign: Optional[str] = UNSET
    message: Optional[str] = UNSET


class LinksCampaignsLinksResponseDict(TypedDict):
    campaignid: NotRequired[str]
    messageid: NotRequired[str]
    link: NotRequired[str]
    name: NotRequired[str]
    ref: NotRequired[str]
    tracked: NotRequired[str]
    links: NotRequired[LinksLinksCampaignsLinksResponseDict]
    id: NotRequired[str]
    campaign: NotRequired[str]
    message: NotRequired[str]

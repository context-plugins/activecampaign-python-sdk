from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksLinksCampaignsLinksResponse(SdkBaseModel):
    campaign: Optional[str] = UNSET
    message: Optional[str] = UNSET


class LinksLinksCampaignsLinksResponseDict(TypedDict):
    campaign: NotRequired[str]
    message: NotRequired[str]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_automations_api import (
    LinksActiveCampaignApiV3AutomationsApi,
    LinksActiveCampaignApiV3AutomationsApiDict,
)


class Automation(SdkBaseModel):
    name: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    userid: Optional[str] = UNSET
    status: Optional[str] = UNSET
    entered: Optional[str] = UNSET
    exited: Optional[str] = UNSET
    hidden: Optional[str] = UNSET
    defaultscreenshot: Optional[str] = UNSET
    screenshot: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3AutomationsApi] = UNSET
    id: Optional[str] = UNSET


class AutomationDict(TypedDict):
    name: NotRequired[str]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    userid: NotRequired[str]
    status: NotRequired[str]
    entered: NotRequired[str]
    exited: NotRequired[str]
    hidden: NotRequired[str]
    defaultscreenshot: NotRequired[str]
    screenshot: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3AutomationsApiDict]
    id: NotRequired[str]

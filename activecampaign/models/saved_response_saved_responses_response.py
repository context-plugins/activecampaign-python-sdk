from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_saved_responses_api import (
    LinksActiveCampaignApiV3SavedResponsesApi,
    LinksActiveCampaignApiV3SavedResponsesApiDict,
)


class SavedResponseSavedResponsesResponse(SdkBaseModel):
    title: Optional[str] = UNSET
    subject: Optional[str] = UNSET
    body: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3SavedResponsesApi] = UNSET
    id: Optional[str] = UNSET


class SavedResponseSavedResponsesResponseDict(TypedDict):
    title: NotRequired[str]
    subject: NotRequired[str]
    body: NotRequired[str]
    cdate: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3SavedResponsesApiDict]
    id: NotRequired[str]

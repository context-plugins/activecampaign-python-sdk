from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_saved_responses_api import (
    LinksActiveCampaignApiV3SavedResponsesApi,
    LinksActiveCampaignApiV3SavedResponsesApiDict,
)


class SavedResponseSavedResponsesResponseUpdateASavedResponse(SdkBaseModel):
    title: Optional[str] = UNSET
    subject: Optional[str] = UNSET
    body: Optional[str] = UNSET
    ldate: Optional[Any] = UNSET
    last_sent_user_id: Optional[Any] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3SavedResponsesApi] = UNSET
    id: Optional[str] = UNSET


class SavedResponseSavedResponsesResponseUpdateASavedResponseDict(TypedDict):
    title: NotRequired[str]
    subject: NotRequired[str]
    body: NotRequired[str]
    ldate: NotRequired[Any]
    last_sent_user_id: NotRequired[Any]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3SavedResponsesApiDict]
    id: NotRequired[str]

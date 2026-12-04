from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_messages_api import (
    LinksActiveCampaignApiV3MessagesApi,
    LinksActiveCampaignApiV3MessagesApiDict,
)


class MessageMessagesResponse(SdkBaseModel):
    fromname: Optional[str] = UNSET
    fromemail: Optional[str] = UNSET
    reply2: Optional[str] = UNSET
    subject: Optional[str] = UNSET
    preheader_text: Optional[str] = UNSET
    text: Optional[str] = UNSET
    html: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3MessagesApi] = UNSET
    id: Optional[str] = UNSET


class MessageMessagesResponseDict(TypedDict):
    fromname: NotRequired[str]
    fromemail: NotRequired[str]
    reply2: NotRequired[str]
    subject: NotRequired[str]
    preheader_text: NotRequired[str]
    text: NotRequired[str]
    html: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3MessagesApiDict]
    id: NotRequired[str]

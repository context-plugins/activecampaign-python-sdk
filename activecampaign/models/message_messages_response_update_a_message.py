from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_messages_api import (
    LinksActiveCampaignApiV3MessagesApi,
    LinksActiveCampaignApiV3MessagesApiDict,
)


class MessageMessagesResponseUpdateAMessage(SdkBaseModel):
    userid: Optional[str] = UNSET
    ed_instanceid: Optional[str] = UNSET
    ed_version: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    name: Optional[str] = UNSET
    fromname: Optional[str] = UNSET
    fromemail: Optional[str] = UNSET
    reply2: Optional[str] = UNSET
    priority: Optional[str] = UNSET
    charset: Optional[str] = UNSET
    encoding: Optional[str] = UNSET
    format: Optional[str] = UNSET
    subject: Optional[str] = UNSET
    preheader_text: Optional[str] = UNSET
    text: Optional[str] = UNSET
    html: Optional[str] = UNSET
    htmlfetch: Optional[str] = UNSET
    textfetch: Optional[str] = UNSET
    hidden: Optional[str] = UNSET
    preview_mime: Optional[str] = UNSET
    preview_data: Optional[Any] = UNSET
    has_predictive_content: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3MessagesApi] = UNSET
    id: Optional[str] = UNSET
    user: Optional[Any] = UNSET


class MessageMessagesResponseUpdateAMessageDict(TypedDict):
    userid: NotRequired[str]
    ed_instanceid: NotRequired[str]
    ed_version: NotRequired[str]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    name: NotRequired[str]
    fromname: NotRequired[str]
    fromemail: NotRequired[str]
    reply2: NotRequired[str]
    priority: NotRequired[str]
    charset: NotRequired[str]
    encoding: NotRequired[str]
    format: NotRequired[str]
    subject: NotRequired[str]
    preheader_text: NotRequired[str]
    text: NotRequired[str]
    html: NotRequired[str]
    htmlfetch: NotRequired[str]
    textfetch: NotRequired[str]
    hidden: NotRequired[str]
    preview_mime: NotRequired[str]
    preview_data: NotRequired[Any]
    has_predictive_content: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3MessagesApiDict]
    id: NotRequired[str]
    user: NotRequired[Any]

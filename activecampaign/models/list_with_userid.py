from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_lists_api import (
    LinksActiveCampaignApiV3ListsApi,
    LinksActiveCampaignApiV3ListsApiDict,
)


class ListWithUserid(SdkBaseModel):
    stringid: Optional[str] = UNSET
    userid: Optional[str] = UNSET
    name: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    p_use_tracking: Optional[str] = UNSET
    p_use_analytics_read: Optional[str] = UNSET
    p_use_analytics_link: Optional[str] = UNSET
    p_use_twitter: Optional[str] = UNSET
    p_use_facebook: Optional[str] = UNSET
    p_embed_image: Optional[str] = UNSET
    p_use_captcha: Optional[str] = UNSET
    send_last_broadcast: Optional[str] = UNSET
    private: Optional[str] = UNSET
    analytics_domains: Optional[Any] = UNSET
    analytics_source: Optional[str] = UNSET
    analytics_ua: Optional[str] = UNSET
    twitter_token: Optional[str] = UNSET
    twitter_token_secret: Optional[str] = UNSET
    facebook_session: Optional[Any] = UNSET
    carboncopy: Optional[Any] = UNSET
    subscription_notify: Optional[Any] = UNSET
    unsubscription_notify: Optional[Any] = UNSET
    require_name: Optional[str] = UNSET
    get_unsubscribe_reason: Optional[str] = UNSET
    to_name: Optional[str] = UNSET
    optinoptout: Optional[str] = UNSET
    sender_name: Optional[str] = UNSET
    sender_addr1: Optional[str] = UNSET
    sender_addr2: Optional[str] = UNSET
    sender_city: Optional[str] = UNSET
    sender_state: Optional[str] = UNSET
    sender_zip: Optional[str] = UNSET
    sender_country: Optional[str] = UNSET
    sender_phone: Optional[str] = UNSET
    sender_url: Optional[str] = UNSET
    sender_reminder: Optional[str] = UNSET
    fulladdress: Optional[str] = UNSET
    optinmessageid: Optional[str] = UNSET
    optoutconf: Optional[str] = UNSET
    deletestamp: Optional[Any] = UNSET
    udate: Optional[Any] = UNSET
    links: Optional[LinksActiveCampaignApiV3ListsApi] = UNSET
    id: Optional[str] = UNSET
    user: Optional[str] = UNSET


class ListWithUseridDict(TypedDict):
    stringid: NotRequired[str]
    userid: NotRequired[str]
    name: NotRequired[str]
    cdate: NotRequired[str]
    p_use_tracking: NotRequired[str]
    p_use_analytics_read: NotRequired[str]
    p_use_analytics_link: NotRequired[str]
    p_use_twitter: NotRequired[str]
    p_use_facebook: NotRequired[str]
    p_embed_image: NotRequired[str]
    p_use_captcha: NotRequired[str]
    send_last_broadcast: NotRequired[str]
    private: NotRequired[str]
    analytics_domains: NotRequired[Any]
    analytics_source: NotRequired[str]
    analytics_ua: NotRequired[str]
    twitter_token: NotRequired[str]
    twitter_token_secret: NotRequired[str]
    facebook_session: NotRequired[Any]
    carboncopy: NotRequired[Any]
    subscription_notify: NotRequired[Any]
    unsubscription_notify: NotRequired[Any]
    require_name: NotRequired[str]
    get_unsubscribe_reason: NotRequired[str]
    to_name: NotRequired[str]
    optinoptout: NotRequired[str]
    sender_name: NotRequired[str]
    sender_addr1: NotRequired[str]
    sender_addr2: NotRequired[str]
    sender_city: NotRequired[str]
    sender_state: NotRequired[str]
    sender_zip: NotRequired[str]
    sender_country: NotRequired[str]
    sender_phone: NotRequired[str]
    sender_url: NotRequired[str]
    sender_reminder: NotRequired[str]
    fulladdress: NotRequired[str]
    optinmessageid: NotRequired[str]
    optoutconf: NotRequired[str]
    deletestamp: NotRequired[Any]
    udate: NotRequired[Any]
    links: NotRequired[LinksActiveCampaignApiV3ListsApiDict]
    id: NotRequired[str]
    user: NotRequired[str]

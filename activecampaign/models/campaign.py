from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_campaigns_api import (
    LinksActiveCampaignApiV3CampaignsApi,
    LinksActiveCampaignApiV3CampaignsApiDict,
)


class Campaign(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    userid: Optional[str] = UNSET
    segmentid: Optional[str] = UNSET
    bounceid: Optional[str] = UNSET
    realcid: Optional[str] = UNSET
    sendid: Optional[str] = UNSET
    threadid: Optional[str] = UNSET
    seriesid: Optional[str] = UNSET
    formid: Optional[str] = UNSET
    basetemplateid: Optional[str] = UNSET
    basemessageid: Optional[str] = UNSET
    addressid: Optional[str] = UNSET
    source: Optional[str] = UNSET
    name: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    mdate: Optional[str] = UNSET
    sdate: Optional[Any] = UNSET
    ldate: Optional[Any] = UNSET
    send_amt: Optional[str] = UNSET
    total_amt: Optional[str] = UNSET
    opens: Optional[str] = UNSET
    uniqueopens: Optional[str] = UNSET
    linkclicks: Optional[str] = UNSET
    uniquelinkclicks: Optional[str] = UNSET
    subscriberclicks: Optional[str] = UNSET
    forwards: Optional[str] = UNSET
    uniqueforwards: Optional[str] = UNSET
    hardbounces: Optional[str] = UNSET
    softbounces: Optional[str] = UNSET
    unsubscribes: Optional[str] = UNSET
    unsubreasons: Optional[str] = UNSET
    updates: Optional[str] = UNSET
    socialshares: Optional[str] = UNSET
    replies: Optional[str] = UNSET
    uniquereplies: Optional[str] = UNSET
    status: Optional[str] = UNSET
    public: Optional[str] = UNSET
    mail_transfer: Optional[str] = UNSET
    mail_send: Optional[str] = UNSET
    mail_cleanup: Optional[str] = UNSET
    mailer_log_file: Optional[str] = UNSET
    tracklinks: Optional[str] = UNSET
    tracklinksanalytics: Optional[str] = UNSET
    trackreads: Optional[str] = UNSET
    trackreadsanalytics: Optional[str] = UNSET
    analytics_campaign_name: Optional[str] = UNSET
    tweet: Optional[str] = UNSET
    facebook: Optional[str] = UNSET
    survey: Optional[str] = UNSET
    embed_images: Optional[str] = UNSET
    htmlunsub: Optional[str] = UNSET
    textunsub: Optional[str] = UNSET
    htmlunsubdata: Optional[Any] = UNSET
    textunsubdata: Optional[Any] = UNSET
    recurring: Optional[str] = UNSET
    willrecur: Optional[str] = UNSET
    split_type: Optional[str] = UNSET
    split_content: Optional[str] = UNSET
    split_offset: Optional[str] = UNSET
    split_offset_type: Optional[str] = UNSET
    split_winner_messageid: Optional[str] = UNSET
    split_winner_awaiting: Optional[str] = UNSET
    responder_offset: Optional[str] = UNSET
    responder_type: Optional[str] = UNSET
    responder_existing: Optional[str] = UNSET
    reminder_field: Optional[str] = UNSET
    reminder_format: Optional[Any] = UNSET
    reminder_type: Optional[str] = UNSET
    reminder_offset: Optional[str] = UNSET
    reminder_offset_type: Optional[str] = UNSET
    reminder_offset_sign: Optional[str] = UNSET
    reminder_last_cron_run: Optional[Any] = UNSET
    activerss_interval: Optional[str] = UNSET
    activerss_url: Optional[Any] = UNSET
    activerss_items: Optional[str] = UNSET
    ip4: Optional[str] = UNSET
    laststep: Optional[str] = UNSET
    managetext: Optional[str] = UNSET
    schedule: Optional[str] = UNSET
    scheduleddate: Optional[Any] = UNSET
    waitpreview: Optional[str] = UNSET
    deletestamp: Optional[Any] = UNSET
    replysys: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3CampaignsApi] = UNSET
    id: Optional[str] = UNSET
    user: Optional[str] = UNSET
    automation: Optional[Any] = UNSET


class CampaignDict(TypedDict):
    type_: NotRequired[str]
    userid: NotRequired[str]
    segmentid: NotRequired[str]
    bounceid: NotRequired[str]
    realcid: NotRequired[str]
    sendid: NotRequired[str]
    threadid: NotRequired[str]
    seriesid: NotRequired[str]
    formid: NotRequired[str]
    basetemplateid: NotRequired[str]
    basemessageid: NotRequired[str]
    addressid: NotRequired[str]
    source: NotRequired[str]
    name: NotRequired[str]
    cdate: NotRequired[str]
    mdate: NotRequired[str]
    sdate: NotRequired[Any]
    ldate: NotRequired[Any]
    send_amt: NotRequired[str]
    total_amt: NotRequired[str]
    opens: NotRequired[str]
    uniqueopens: NotRequired[str]
    linkclicks: NotRequired[str]
    uniquelinkclicks: NotRequired[str]
    subscriberclicks: NotRequired[str]
    forwards: NotRequired[str]
    uniqueforwards: NotRequired[str]
    hardbounces: NotRequired[str]
    softbounces: NotRequired[str]
    unsubscribes: NotRequired[str]
    unsubreasons: NotRequired[str]
    updates: NotRequired[str]
    socialshares: NotRequired[str]
    replies: NotRequired[str]
    uniquereplies: NotRequired[str]
    status: NotRequired[str]
    public: NotRequired[str]
    mail_transfer: NotRequired[str]
    mail_send: NotRequired[str]
    mail_cleanup: NotRequired[str]
    mailer_log_file: NotRequired[str]
    tracklinks: NotRequired[str]
    tracklinksanalytics: NotRequired[str]
    trackreads: NotRequired[str]
    trackreadsanalytics: NotRequired[str]
    analytics_campaign_name: NotRequired[str]
    tweet: NotRequired[str]
    facebook: NotRequired[str]
    survey: NotRequired[str]
    embed_images: NotRequired[str]
    htmlunsub: NotRequired[str]
    textunsub: NotRequired[str]
    htmlunsubdata: NotRequired[Any]
    textunsubdata: NotRequired[Any]
    recurring: NotRequired[str]
    willrecur: NotRequired[str]
    split_type: NotRequired[str]
    split_content: NotRequired[str]
    split_offset: NotRequired[str]
    split_offset_type: NotRequired[str]
    split_winner_messageid: NotRequired[str]
    split_winner_awaiting: NotRequired[str]
    responder_offset: NotRequired[str]
    responder_type: NotRequired[str]
    responder_existing: NotRequired[str]
    reminder_field: NotRequired[str]
    reminder_format: NotRequired[Any]
    reminder_type: NotRequired[str]
    reminder_offset: NotRequired[str]
    reminder_offset_type: NotRequired[str]
    reminder_offset_sign: NotRequired[str]
    reminder_last_cron_run: NotRequired[Any]
    activerss_interval: NotRequired[str]
    activerss_url: NotRequired[Any]
    activerss_items: NotRequired[str]
    ip4: NotRequired[str]
    laststep: NotRequired[str]
    managetext: NotRequired[str]
    schedule: NotRequired[str]
    scheduleddate: NotRequired[Any]
    waitpreview: NotRequired[str]
    deletestamp: NotRequired[Any]
    replysys: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3CampaignsApiDict]
    id: NotRequired[str]
    user: NotRequired[str]
    automation: NotRequired[Any]

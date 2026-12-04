from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_group_limit import LinksGroupLimit, LinksGroupLimitDict


class GroupLimit(SdkBaseModel):
    groupid: Optional[str] = UNSET
    limit_mail: Optional[str] = Field(default=UNSET, alias="limitMail")
    limit_mail_type: Optional[str] = Field(default=UNSET, alias="limitMailType")
    limit_contact: Optional[str] = Field(default=UNSET, alias="limitContact")
    limit_list: Optional[str] = Field(default=UNSET, alias="limitList")
    limit_campaign: Optional[str] = Field(default=UNSET, alias="limitCampaign")
    limit_campaign_type: Optional[str] = Field(default=UNSET, alias="limitCampaignType")
    limit_attachment: Optional[str] = Field(default=UNSET, alias="limitAttachment")
    limit_user: Optional[str] = Field(default=UNSET, alias="limitUser")
    abuse_ratio: Optional[str] = Field(default=UNSET, alias="abuseRatio")
    force_sender_info: Optional[str] = Field(default=UNSET, alias="forceSenderInfo")
    links: Optional[LinksGroupLimit] = UNSET
    id: Optional[str] = UNSET
    group: Optional[str] = UNSET


class GroupLimitDict(TypedDict):
    groupid: NotRequired[str]
    limit_mail: NotRequired[str]
    limit_mail_type: NotRequired[str]
    limit_contact: NotRequired[str]
    limit_list: NotRequired[str]
    limit_campaign: NotRequired[str]
    limit_campaign_type: NotRequired[str]
    limit_attachment: NotRequired[str]
    limit_user: NotRequired[str]
    abuse_ratio: NotRequired[str]
    force_sender_info: NotRequired[str]
    links: NotRequired[LinksGroupLimitDict]
    id: NotRequired[str]
    group: NotRequired[str]

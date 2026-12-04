from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_users_api import (
    LinksActiveCampaignApiV3UsersApi,
    LinksActiveCampaignApiV3UsersApiDict,
)


class UserUsersResponse(SdkBaseModel):
    username: Optional[str] = UNSET
    email: Optional[str] = UNSET
    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    lang: Optional[str] = UNSET
    local_zoneid: Optional[str] = Field(default=UNSET, alias="localZoneid")
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3UsersApi] = UNSET
    id: Optional[str] = UNSET


class UserUsersResponseDict(TypedDict):
    username: NotRequired[str]
    email: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    lang: NotRequired[str]
    local_zoneid: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3UsersApiDict]
    id: NotRequired[str]

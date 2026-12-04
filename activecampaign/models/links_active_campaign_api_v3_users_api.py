from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksActiveCampaignApiV3UsersApi(SdkBaseModel):
    lists: Optional[str] = UNSET
    user_group: Optional[str] = Field(default=UNSET, alias="userGroup")
    deal_group_totals: Optional[str] = Field(default=UNSET, alias="dealGroupTotals")
    deal_group_users: Optional[str] = Field(default=UNSET, alias="dealGroupUsers")
    configs: Optional[str] = UNSET
    deal_connection: Optional[str] = Field(default=UNSET, alias="dealConnection")
    user_conversations_permission: Optional[str] = Field(default=UNSET, alias="userConversationsPermission")
    seat_user: Optional[str] = Field(default=UNSET, alias="seatUser")


class LinksActiveCampaignApiV3UsersApiDict(TypedDict):
    lists: NotRequired[str]
    user_group: NotRequired[str]
    deal_group_totals: NotRequired[str]
    deal_group_users: NotRequired[str]
    configs: NotRequired[str]
    deal_connection: NotRequired[str]
    user_conversations_permission: NotRequired[str]
    seat_user: NotRequired[str]

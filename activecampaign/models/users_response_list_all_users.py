from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)
from .user_with_phone import UserWithPhone, UserWithPhoneDict


class UsersResponseListAllUsers(SdkBaseModel):
    users: Optional[list[UserWithPhone]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class UsersResponseListAllUsersDict(TypedDict):
    users: NotRequired[list[UserWithPhoneDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

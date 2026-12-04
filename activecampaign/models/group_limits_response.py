from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_limit import GroupLimit, GroupLimitDict
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class GroupLimitsResponse(SdkBaseModel):
    group_limits: Optional[list[GroupLimit]] = Field(default=UNSET, alias="groupLimits")
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class GroupLimitsResponseDict(TypedDict):
    group_limits: NotRequired[list[GroupLimitDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

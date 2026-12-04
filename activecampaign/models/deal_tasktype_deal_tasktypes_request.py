from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_active_campaign_api_v3_deals_api import (
    StatusActiveCampaignApiV3DealsApi,
    StatusActiveCampaignApiV3DealsApiOrStr,
)


class DealTasktypeDealTasktypesRequest(SdkBaseModel):
    title: Optional[str] = UNSET
    """Deal task type's title. The title should be unique among deal task types."""

    status: StatusActiveCampaignApiV3DealsApiOrStr = StatusActiveCampaignApiV3DealsApi._0
    """0 - Active status, 1 - Disabled status"""


class DealTasktypeDealTasktypesRequestDict(TypedDict):
    title: NotRequired[str]
    status: NotRequired[StatusActiveCampaignApiV3DealsApiOrStr]

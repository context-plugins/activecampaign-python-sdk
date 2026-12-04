from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_active_campaign_api_v3_deals_api import StatusActiveCampaignApiV3DealsApiOrStr


class DealTasktype(SdkBaseModel):
    title: str
    """Deal task type's title. The title should be unique among deal task types."""

    status: Optional[StatusActiveCampaignApiV3DealsApiOrStr] = UNSET
    """0 - Active status, 1 - Disabled status"""


class DealTasktypeDict(TypedDict):
    title: str
    status: NotRequired[StatusActiveCampaignApiV3DealsApiOrStr]

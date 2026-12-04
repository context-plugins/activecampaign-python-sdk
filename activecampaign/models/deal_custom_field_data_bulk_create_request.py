from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .array_active_campaign_api_v3_deals_api import (
    ArrayActiveCampaignApiV3DealsApi,
    ArrayActiveCampaignApiV3DealsApiDict,
)


class DealCustomFieldDataBulkCreateRequest(SdkBaseModel):
    array: Optional[ArrayActiveCampaignApiV3DealsApi] = UNSET


class DealCustomFieldDataBulkCreateRequestDict(TypedDict):
    array: NotRequired[ArrayActiveCampaignApiV3DealsApiDict]

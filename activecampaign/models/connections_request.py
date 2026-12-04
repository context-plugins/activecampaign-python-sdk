from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_active_campaign_api_v3_other_api import (
    ConnectionActiveCampaignApiV3OtherApi,
    ConnectionActiveCampaignApiV3OtherApiDict,
)


class ConnectionsRequest(SdkBaseModel):
    connection: Optional[ConnectionActiveCampaignApiV3OtherApi] = UNSET


class ConnectionsRequestDict(TypedDict):
    connection: NotRequired[ConnectionActiveCampaignApiV3OtherApiDict]

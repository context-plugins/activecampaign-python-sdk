from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_connections_response_list_all_connections import (
    ConnectionConnectionsResponseListAllConnections,
    ConnectionConnectionsResponseListAllConnectionsDict,
)
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)


class ConnectionsResponseListAllConnections(SdkBaseModel):
    connections: Optional[list[ConnectionConnectionsResponseListAllConnections]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class ConnectionsResponseListAllConnectionsDict(TypedDict):
    connections: NotRequired[list[ConnectionConnectionsResponseListAllConnectionsDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

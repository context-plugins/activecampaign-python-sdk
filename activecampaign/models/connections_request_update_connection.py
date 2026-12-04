from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_connections_request import ConnectionConnectionsRequest, ConnectionConnectionsRequestDict


class ConnectionsRequestUpdateConnection(SdkBaseModel):
    connection: Optional[ConnectionConnectionsRequest] = UNSET


class ConnectionsRequestUpdateConnectionDict(TypedDict):
    connection: NotRequired[ConnectionConnectionsRequestDict]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_connections_response import ConnectionConnectionsResponse, ConnectionConnectionsResponseDict


class ConnectionsResponse(SdkBaseModel):
    connection: Optional[ConnectionConnectionsResponse] = UNSET


class ConnectionsResponseDict(TypedDict):
    connection: NotRequired[ConnectionConnectionsResponseDict]

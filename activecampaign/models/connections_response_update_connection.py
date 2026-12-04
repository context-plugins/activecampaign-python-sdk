from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_connections_response_update_connection import (
    ConnectionConnectionsResponseUpdateConnection,
    ConnectionConnectionsResponseUpdateConnectionDict,
)


class ConnectionsResponseUpdateConnection(SdkBaseModel):
    connection: Optional[ConnectionConnectionsResponseUpdateConnection] = UNSET


class ConnectionsResponseUpdateConnectionDict(TypedDict):
    connection: NotRequired[ConnectionConnectionsResponseUpdateConnectionDict]

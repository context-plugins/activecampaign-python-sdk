from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionConnectionsRequest(SdkBaseModel):
    service: Optional[str] = UNSET
    """The name of the service."""

    externalid: Optional[str] = UNSET
    """The id of the account in the external service."""

    name: Optional[str] = UNSET
    """The name associated with the account in the external service."""

    logo_url: Optional[str] = Field(default=UNSET, alias="logoUrl")
    """The URL to a logo image for the third-party service."""

    link_url: Optional[str] = Field(default=UNSET, alias="linkUrl")
    """The link to the third-party integrator's site."""

    status: Optional[int] = UNSET
    """The status of the connection (0 = error; 1 = connected)"""

    sync_status: Optional[int] = Field(default=UNSET, alias="syncStatus")
    """The status of a sync triggered on the connection (0 = sync stopped; 1 = sync running)."""


class ConnectionConnectionsRequestDict(TypedDict):
    service: NotRequired[str]
    externalid: NotRequired[str]
    name: NotRequired[str]
    logo_url: NotRequired[str]
    link_url: NotRequired[str]
    status: NotRequired[int]
    sync_status: NotRequired[int]

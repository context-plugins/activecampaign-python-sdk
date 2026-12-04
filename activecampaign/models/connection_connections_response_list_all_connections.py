from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_other_api import (
    LinksActiveCampaignApiV3OtherApi,
    LinksActiveCampaignApiV3OtherApiDict,
)


class ConnectionConnectionsResponseListAllConnections(SdkBaseModel):
    service: Optional[str] = UNSET
    externalid: Optional[str] = UNSET
    name: Optional[str] = UNSET
    is_internal: Optional[str] = Field(default=UNSET, alias="isInternal")
    status: Optional[str] = UNSET
    sync_status: Optional[str] = Field(default=UNSET, alias="syncStatus")
    last_sync: Optional[str] = Field(default=UNSET, alias="lastSync")
    logo_url: Optional[str] = Field(default=UNSET, alias="logoUrl")
    link_url: Optional[str] = Field(default=UNSET, alias="linkUrl")
    list_id: Optional[str] = Field(default=UNSET, alias="listId")
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3OtherApi] = UNSET
    id: Optional[str] = UNSET


class ConnectionConnectionsResponseListAllConnectionsDict(TypedDict):
    service: NotRequired[str]
    externalid: NotRequired[str]
    name: NotRequired[str]
    is_internal: NotRequired[str]
    status: NotRequired[str]
    sync_status: NotRequired[str]
    last_sync: NotRequired[str]
    logo_url: NotRequired[str]
    link_url: NotRequired[str]
    list_id: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3OtherApiDict]
    id: NotRequired[str]

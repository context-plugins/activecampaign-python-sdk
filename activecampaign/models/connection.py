from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_connection import LinksConnection, LinksConnectionDict


class Connection(SdkBaseModel):
    service: Optional[str] = UNSET
    externalid: Optional[str] = UNSET
    name: Optional[str] = UNSET
    is_internal: Optional[str] = Field(default=UNSET, alias="isInternal")
    connection_type: Optional[str] = Field(default=UNSET, alias="connectionType")
    status: Optional[str] = UNSET
    sync_status: Optional[str] = Field(default=UNSET, alias="syncStatus")
    sync_request_time: Optional[Any] = UNSET
    sync_start_time: Optional[Any] = UNSET
    last_sync: Optional[Any] = Field(default=UNSET, alias="lastSync")
    logo_url: Optional[str] = Field(default=UNSET, alias="logoUrl")
    link_url: Optional[str] = Field(default=UNSET, alias="linkUrl")
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    credential_expiration: Optional[Any] = Field(default=UNSET, alias="credentialExpiration")
    links: Optional[LinksConnection] = UNSET
    id: Optional[str] = UNSET
    service_name: Optional[str] = Field(default=UNSET, alias="serviceName")


class ConnectionDict(TypedDict):
    service: NotRequired[str]
    externalid: NotRequired[str]
    name: NotRequired[str]
    is_internal: NotRequired[str]
    connection_type: NotRequired[str]
    status: NotRequired[str]
    sync_status: NotRequired[str]
    sync_request_time: NotRequired[Any]
    sync_start_time: NotRequired[Any]
    last_sync: NotRequired[Any]
    logo_url: NotRequired[str]
    link_url: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    credential_expiration: NotRequired[Any]
    links: NotRequired[LinksConnectionDict]
    id: NotRequired[str]
    service_name: NotRequired[str]

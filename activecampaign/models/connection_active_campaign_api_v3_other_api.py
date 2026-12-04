from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionActiveCampaignApiV3OtherApi(SdkBaseModel):
    service: str
    """The name of the service."""

    externalid: str
    """The id of the account in the external service."""

    name: str
    """The name associated with the account in the external service. Often this will be a company name (e.g., 'My
    Toystore, Inc.')."""

    logo_url: str = Field(alias="logoUrl")
    """The URL to a logo image for the external service."""

    link_url: str = Field(alias="linkUrl")
    """The URL to a page where the integration with the external service can be managed in the third-party's website."""

    list_id: Optional[str] = Field(default=UNSET, alias="listId")
    """The ID of list where new contacts from connection will be synced"""


class ConnectionActiveCampaignApiV3OtherApiDict(TypedDict):
    service: str
    externalid: str
    name: str
    logo_url: str
    link_url: str
    list_id: NotRequired[str]

from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_contacts_api import (
    LinksActiveCampaignApiV3ContactsApi,
    LinksActiveCampaignApiV3ContactsApiDict,
)


class FieldValueContactsResponse(SdkBaseModel):
    contact: Optional[str] = UNSET
    field: Optional[str] = UNSET
    value: Optional[Any] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3ContactsApi] = UNSET
    id: Optional[str] = UNSET
    owner: Optional[str] = UNSET


class FieldValueContactsResponseDict(TypedDict):
    contact: NotRequired[str]
    field: NotRequired[str]
    value: NotRequired[Any]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3ContactsApiDict]
    id: NotRequired[str]
    owner: NotRequired[str]

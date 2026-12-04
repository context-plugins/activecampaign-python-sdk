from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_active_campaign_api_v3_contacts_api import (
    LinksActiveCampaignApiV3ContactsApi,
    LinksActiveCampaignApiV3ContactsApiDict,
)


class FieldValueContactsFieldValuesResponse(SdkBaseModel):
    contact: Optional[str] = UNSET
    field: Optional[str] = UNSET
    value: Optional[str] = UNSET
    cdate: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    created_by: Optional[str] = UNSET
    updated_by: Optional[str] = UNSET
    links: Optional[LinksActiveCampaignApiV3ContactsApi] = UNSET
    id: Optional[str] = UNSET
    owner: Optional[str] = UNSET


class FieldValueContactsFieldValuesResponseDict(TypedDict):
    contact: NotRequired[str]
    field: NotRequired[str]
    value: NotRequired[str]
    cdate: NotRequired[str]
    udate: NotRequired[str]
    created_by: NotRequired[str]
    updated_by: NotRequired[str]
    links: NotRequired[LinksActiveCampaignApiV3ContactsApiDict]
    id: NotRequired[str]
    owner: NotRequired[str]

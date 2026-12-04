from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_active_campaign_api_v3_contacts_api import (
    ContactActiveCampaignApiV3ContactsApi,
    ContactActiveCampaignApiV3ContactsApiDict,
)


class ContactsRequest(SdkBaseModel):
    contact: Optional[ContactActiveCampaignApiV3ContactsApi] = UNSET


class ContactsRequestDict(TypedDict):
    contact: NotRequired[ContactActiveCampaignApiV3ContactsApiDict]

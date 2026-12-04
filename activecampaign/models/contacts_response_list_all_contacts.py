from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_contacts_response_list_all_contacts import (
    ContactContactsResponseListAllContacts,
    ContactContactsResponseListAllContactsDict,
)
from .meta_active_campaign_api_v3_contacts_api import (
    MetaActiveCampaignApiV3ContactsApi,
    MetaActiveCampaignApiV3ContactsApiDict,
)


class ContactsResponseListAllContacts(SdkBaseModel):
    contacts: Optional[list[ContactContactsResponseListAllContacts]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3ContactsApi] = UNSET


class ContactsResponseListAllContactsDict(TypedDict):
    contacts: NotRequired[list[ContactContactsResponseListAllContactsDict]]
    meta: NotRequired[MetaActiveCampaignApiV3ContactsApiDict]

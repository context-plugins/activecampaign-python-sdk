from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .note_active_campaign_api_v3_contacts_api import (
    NoteActiveCampaignApiV3ContactsApi,
    NoteActiveCampaignApiV3ContactsApiDict,
)


class ContactsNotesResponse(SdkBaseModel):
    notes: Optional[list[NoteActiveCampaignApiV3ContactsApi]] = UNSET


class ContactsNotesResponseDict(TypedDict):
    notes: NotRequired[list[NoteActiveCampaignApiV3ContactsApiDict]]

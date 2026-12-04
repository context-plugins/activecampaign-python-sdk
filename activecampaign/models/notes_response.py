from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .meta_active_campaign_api_v3_addresses_api import (
    MetaActiveCampaignApiV3AddressesApi,
    MetaActiveCampaignApiV3AddressesApiDict,
)
from .note_active_campaign_api_v3_notes_api import NoteActiveCampaignApiV3NotesApi, NoteActiveCampaignApiV3NotesApiDict


class NotesResponse(SdkBaseModel):
    notes: Optional[list[NoteActiveCampaignApiV3NotesApi]] = UNSET
    meta: Optional[MetaActiveCampaignApiV3AddressesApi] = UNSET


class NotesResponseDict(TypedDict):
    notes: NotRequired[list[NoteActiveCampaignApiV3NotesApiDict]]
    meta: NotRequired[MetaActiveCampaignApiV3AddressesApiDict]

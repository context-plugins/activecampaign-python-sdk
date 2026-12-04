from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_active_campaign_api_v3_fields_api import (
    ContactActiveCampaignApiV3FieldsApi,
    ContactActiveCampaignApiV3FieldsApiDict,
)
from .note_notes_response import NoteNotesResponse, NoteNotesResponseDict


class NotesResponseCreateANote(SdkBaseModel):
    contacts: Optional[list[ContactActiveCampaignApiV3FieldsApi]] = UNSET
    note: Optional[NoteNotesResponse] = UNSET


class NotesResponseCreateANoteDict(TypedDict):
    contacts: NotRequired[list[ContactActiveCampaignApiV3FieldsApiDict]]
    note: NotRequired[NoteNotesResponseDict]

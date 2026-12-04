from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .note_deals_notes_request import NoteDealsNotesRequest, NoteDealsNotesRequestDict


class DealsNotesRequestUpdateADealNote(SdkBaseModel):
    note: Optional[NoteDealsNotesRequest] = UNSET


class DealsNotesRequestUpdateADealNoteDict(TypedDict):
    note: NotRequired[NoteDealsNotesRequestDict]

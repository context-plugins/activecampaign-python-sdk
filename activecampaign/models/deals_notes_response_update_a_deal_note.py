from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_deals_notes_response_update_a_deal_note import (
    DealDealsNotesResponseUpdateADealNote,
    DealDealsNotesResponseUpdateADealNoteDict,
)
from .note_deals_notes_response import NoteDealsNotesResponse, NoteDealsNotesResponseDict


class DealsNotesResponseUpdateADealNote(SdkBaseModel):
    deals: Optional[list[DealDealsNotesResponseUpdateADealNote]] = UNSET
    note: Optional[NoteDealsNotesResponse] = UNSET


class DealsNotesResponseUpdateADealNoteDict(TypedDict):
    deals: NotRequired[list[DealDealsNotesResponseUpdateADealNoteDict]]
    note: NotRequired[NoteDealsNotesResponseDict]

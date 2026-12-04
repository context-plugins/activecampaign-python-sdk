from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deal_deals_notes_response import DealDealsNotesResponse, DealDealsNotesResponseDict
from .note_deals_notes_response import NoteDealsNotesResponse, NoteDealsNotesResponseDict


class DealsNotesResponse(SdkBaseModel):
    deals: Optional[list[DealDealsNotesResponse]] = UNSET
    note: Optional[NoteDealsNotesResponse] = UNSET


class DealsNotesResponseDict(TypedDict):
    deals: NotRequired[list[DealDealsNotesResponseDict]]
    note: NotRequired[NoteDealsNotesResponseDict]

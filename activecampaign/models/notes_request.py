from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .note_notes_request import NoteNotesRequest, NoteNotesRequestDict


class NotesRequest(SdkBaseModel):
    note: Optional[NoteNotesRequest] = UNSET


class NotesRequestDict(TypedDict):
    note: NotRequired[NoteNotesRequestDict]

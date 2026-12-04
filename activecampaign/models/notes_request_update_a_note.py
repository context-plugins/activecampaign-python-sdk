from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .note_notes_request_update_a_note import NoteNotesRequestUpdateANote, NoteNotesRequestUpdateANoteDict


class NotesRequestUpdateANote(SdkBaseModel):
    note: Optional[NoteNotesRequestUpdateANote] = UNSET


class NotesRequestUpdateANoteDict(TypedDict):
    note: NotRequired[NoteNotesRequestUpdateANoteDict]

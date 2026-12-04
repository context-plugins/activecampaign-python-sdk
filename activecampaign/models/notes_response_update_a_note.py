from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .note_without_is_draft import NoteWithoutIsDraft, NoteWithoutIsDraftDict


class NotesResponseUpdateANote(SdkBaseModel):
    note: Optional[NoteWithoutIsDraft] = UNSET


class NotesResponseUpdateANoteDict(TypedDict):
    note: NotRequired[NoteWithoutIsDraftDict]

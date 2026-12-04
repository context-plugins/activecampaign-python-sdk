from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .note_without_is_draft import NoteWithoutIsDraft, NoteWithoutIsDraftDict


class NotesResponseRetrieveANote(SdkBaseModel):
    note: Optional[NoteWithoutIsDraft] = UNSET


class NotesResponseRetrieveANoteDict(TypedDict):
    note: NotRequired[NoteWithoutIsDraftDict]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .note import Note, NoteDict


class AccountsNotesRequest(SdkBaseModel):
    note: Optional[Note] = UNSET


class AccountsNotesRequestDict(TypedDict):
    note: NotRequired[NoteDict]

from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_accounts_notes_response_update_a_account_note import (
    AccountAccountsNotesResponseUpdateAAccountNote,
    AccountAccountsNotesResponseUpdateAAccountNoteDict,
)
from .note_accounts_notes_response import NoteAccountsNotesResponse, NoteAccountsNotesResponseDict


class AccountsNotesResponseUpdateAAccountNote(SdkBaseModel):
    accounts: Optional[list[AccountAccountsNotesResponseUpdateAAccountNote]] = UNSET
    note: Optional[NoteAccountsNotesResponse] = UNSET


class AccountsNotesResponseUpdateAAccountNoteDict(TypedDict):
    accounts: NotRequired[list[AccountAccountsNotesResponseUpdateAAccountNoteDict]]
    note: NotRequired[NoteAccountsNotesResponseDict]

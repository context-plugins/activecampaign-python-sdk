from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_accounts_notes_response import AccountAccountsNotesResponse, AccountAccountsNotesResponseDict
from .note_accounts_notes_response import NoteAccountsNotesResponse, NoteAccountsNotesResponseDict


class AccountsNotesResponse(SdkBaseModel):
    accounts: Optional[list[AccountAccountsNotesResponse]] = UNSET
    note: Optional[NoteAccountsNotesResponse] = UNSET


class AccountsNotesResponseDict(TypedDict):
    accounts: NotRequired[list[AccountAccountsNotesResponseDict]]
    note: NotRequired[NoteAccountsNotesResponseDict]

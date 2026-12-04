from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactsNotes404ErrorRetrieveContactNotes(SdkBaseModel):
    message: Optional[str] = UNSET


class ContactsNotes404ErrorRetrieveContactNotesDict(TypedDict):
    message: NotRequired[str]

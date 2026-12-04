from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_notes404_error_retrieve_contact_notes import ContactsNotes404ErrorRetrieveContactNotes

RetrieveContactNotesErrorBody: TypeAlias = ContactsNotes404ErrorRetrieveContactNotes | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveContactNotesError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactNotesErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsNotes404ErrorRetrieveContactNotes](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_notes_error_mapper: Final[ErrorMapper[RetrieveContactNotesErrorBody]] = _RetrieveContactNotesError()

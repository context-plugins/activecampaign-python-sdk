from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_contact_data404_error_retrieve_contact_data import ContactsContactData404ErrorRetrieveContactData

RetrieveContactDataErrorBody: TypeAlias = ContactsContactData404ErrorRetrieveContactData | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveContactDataError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactDataErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsContactData404ErrorRetrieveContactData](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_data_error_mapper: Final[ErrorMapper[RetrieveContactDataErrorBody]] = _RetrieveContactDataError()

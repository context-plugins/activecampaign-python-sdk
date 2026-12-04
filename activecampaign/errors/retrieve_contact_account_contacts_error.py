from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_account_contacts404_error_retrieve_contact_account_contacts import (
    ContactsAccountContacts404ErrorRetrieveContactAccountContacts,
)

RetrieveContactAccountContactsErrorBody: TypeAlias = (
    ContactsAccountContacts404ErrorRetrieveContactAccountContacts | RawError
)


@dataclass(frozen=True, slots=True)
class _RetrieveContactAccountContactsError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactAccountContactsErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsAccountContacts404ErrorRetrieveContactAccountContacts](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_account_contacts_error_mapper: Final[
    ErrorMapper[RetrieveContactAccountContactsErrorBody]
] = _RetrieveContactAccountContactsError()

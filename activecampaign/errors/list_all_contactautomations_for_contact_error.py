from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_contact_automations404_error_list_all_contactautomations_for_contact import (
    ContactsContactAutomations404ErrorListAllContactautomationsForContact,
)

ListAllContactautomationsForContactErrorBody: TypeAlias = (
    ContactsContactAutomations404ErrorListAllContactautomationsForContact | RawError
)


@dataclass(frozen=True, slots=True)
class _ListAllContactautomationsForContactError:
    def map(self, status_code: int, content: bytes) -> ListAllContactautomationsForContactErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsContactAutomations404ErrorListAllContactautomationsForContact](content)
            case _:
                return RawError(status_code, content)


list_all_contactautomations_for_contact_error_mapper: Final[
    ErrorMapper[ListAllContactautomationsForContactErrorBody]
] = _ListAllContactautomationsForContactError()

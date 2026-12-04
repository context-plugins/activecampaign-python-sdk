from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_field_values404_error_retrieve_contact_field_values import (
    ContactsFieldValues404ErrorRetrieveContactFieldValues,
)

RetrieveContactFieldValuesErrorBody: TypeAlias = ContactsFieldValues404ErrorRetrieveContactFieldValues | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveContactFieldValuesError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactFieldValuesErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsFieldValues404ErrorRetrieveContactFieldValues](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_field_values_error_mapper: Final[
    ErrorMapper[RetrieveContactFieldValuesErrorBody]
] = _RetrieveContactFieldValuesError()

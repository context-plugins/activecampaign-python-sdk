from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_score_values404_error_retrieve_a_contacts_score_value import (
    ContactsScoreValues404ErrorRetrieveAContactsScoreValue,
)

RetrieveAContactsScoreValueErrorBody: TypeAlias = ContactsScoreValues404ErrorRetrieveAContactsScoreValue | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveAContactsScoreValueError:
    def map(self, status_code: int, content: bytes) -> RetrieveAContactsScoreValueErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsScoreValues404ErrorRetrieveAContactsScoreValue](content)
            case _:
                return RawError(status_code, content)


retrieve_a_contacts_score_value_error_mapper: Final[
    ErrorMapper[RetrieveAContactsScoreValueErrorBody]
] = _RetrieveAContactsScoreValueError()
